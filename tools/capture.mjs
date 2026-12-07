#!/usr/bin/env node
/**
 * Zero-invasion virtual-time CDP video recorder.
 * Records ANY ordinary standalone HTML/Canvas/SVG/CSS/WebGL animation into a frame-exact MP4
 * WITHOUT requiring the artist to import any SDK or obey any framework contract.
 */
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import net from "node:net";
import { spawn } from "node:child_process";
import { pathToFileURL } from "node:url";

function parseArgs(argv) {
  const args = { width: 1280, height: 720, fps: 30, duration: 10, lossless: true };
  const positional = [];
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--out" || a === "-o") args.out = argv[++i];
    else if (a === "--duration" || a === "-d") args.duration = Number(argv[++i]);
    else if (a === "--fps") args.fps = Number(argv[++i]);
    else if (a === "--width") args.width = Number(argv[++i]);
    else if (a === "--height") args.height = Number(argv[++i]);
    else if (a === "--lossless") args.lossless = true;
    else if (a === "--jpeg") args.lossless = false;
    else positional.push(a);
  }
  args.input = positional[0];
  if (!args.input) {
    throw new Error("Usage: node capture.mjs <index.html> --duration <sec> --out <video_silent.mp4> [--fps 30] [--width 1280] [--height 720]");
  }
  if (!args.out) {
    args.out = path.join(path.dirname(path.resolve(args.input)), "..", "out", "video_silent.mp4");
  }
  return args;
}

function findBrowser() {
  const candidates = [
    process.env.BEAT_BRIDGE_BROWSER,
    ...[process.env.ProgramFiles, process.env["ProgramFiles(x86)"]]
      .filter(Boolean)
      .flatMap(dir => [
        path.join(dir, "Google", "Chrome", "Application", "chrome.exe"),
        path.join(dir, "Microsoft", "Edge", "Application", "msedge.exe"),
      ]),
  ].filter(Boolean);
  for (const p of candidates) {
    if (fs.existsSync(p)) return p;
  }
  throw new Error("No Chrome or Edge found. Set BEAT_BRIDGE_BROWSER env var.");
}

function findFreePort() {
  return new Promise((resolve, reject) => {
    const srv = net.createServer();
    srv.unref();
    srv.on("error", reject);
    srv.listen(0, "127.0.0.1", () => {
      const port = srv.address().port;
      srv.close(() => resolve(port));
    });
  });
}

async function waitForCdpTarget(port, timeoutMs = 15000) {
  const deadline = Date.now() + timeoutMs;
  while (Date.now() < deadline) {
    try {
      const res = await fetch(`http://127.0.0.1:${port}/json/list`);
      if (res.ok) {
        const list = await res.json();
        const page = list.find((t) => t.type === "page" && t.webSocketDebuggerUrl);
        if (page) return page.webSocketDebuggerUrl;
      }
    } catch {}
    await new Promise((r) => setTimeout(r, 150));
  }
  throw new Error(`Timed out waiting for headless browser CDP on port ${port}`);
}

class CdpClient {
  constructor(wsUrl) {
    this.wsUrl = wsUrl;
    this.id = 0;
    this.pending = new Map();
    this.events = new Map();
  }
  async connect() {
    this.ws = new WebSocket(this.wsUrl);
    await new Promise((resolve, reject) => {
      this.ws.addEventListener("open", resolve, { once: true });
      this.ws.addEventListener("error", reject, { once: true });
    });
    this.ws.addEventListener("message", (ev) => {
      const msg = JSON.parse(typeof ev.data === "string" ? ev.data : ev.data.toString());
      if (msg.id && this.pending.has(msg.id)) {
        const { resolve, reject } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) reject(new Error(`CDP ${msg.error.code}: ${msg.error.message}`));
        else resolve(msg.result);
      } else if (msg.method && this.events.has(msg.method)) {
        for (const fn of this.events.get(msg.method)) fn(msg.params);
      }
    });
  }
  send(method, params = {}) {
    const id = ++this.id;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
  once(method) {
    return new Promise((resolve) => {
      if (!this.events.has(method)) this.events.set(method, new Set());
      const set = this.events.get(method);
      const wrap = (p) => { set.delete(wrap); resolve(p); };
      set.add(wrap);
    });
  }
  close() {
    try { this.ws?.close(); } catch {}
  }
}

// Injected before any page script runs so ordinary rAF / performance.now / Date.now / CSS animations
// advance deterministically frame-by-frame without requiring ANY framework code from the artist.
const VIRTUAL_CLOCK_PRELOAD = `
(() => {
  const BASE_EPOCH = 1700000000000;
  let vNow = 0;
  let nextRafId = 1;
  let nextTimerId = 1;
  const rafs = new Map();
  const timers = new Map();

  const OrigDate = Date;
  class VirtualDate extends OrigDate {
    constructor(...args) {
      if (args.length === 0) super(BASE_EPOCH + vNow);
      else super(...args);
    }
    static now() { return BASE_EPOCH + vNow; }
  }
  window.Date = VirtualDate;

  try {
    Object.defineProperty(performance, "now", {
      configurable: true,
      writable: true,
      value: () => vNow,
    });
  } catch {
    performance.now = () => vNow;
  }

  window.requestAnimationFrame = (cb) => {
    const id = nextRafId++;
    rafs.set(id, cb);
    return id;
  };
  window.cancelAnimationFrame = (id) => {
    rafs.delete(id);
  };

  window.setTimeout = (fn, delay = 0, ...args) => {
    const id = nextTimerId++;
    timers.set(id, { fn, args, due: vNow + Math.max(0, Number(delay) || 0), interval: null });
    return id;
  };
  window.clearTimeout = (id) => { timers.delete(id); };

  window.setInterval = (fn, delay = 16, ...args) => {
    const id = nextTimerId++;
    const step = Math.max(1, Number(delay) || 16);
    timers.set(id, { fn, args, due: vNow + step, interval: step });
    return id;
  };
  window.clearInterval = (id) => { timers.delete(id); };

  window.__BBS_CAPTURE_MODE__ = true;
  window.__stepVirtualTime = (targetMs) => {
    vNow = targetMs;

    // 1. Fire any due setTimeout / setInterval callbacks
    let safety = 0;
    while (safety++ < 200) {
      let fired = false;
      for (const [id, t] of Array.from(timers.entries())) {
        if (t.due <= vNow) {
          fired = true;
          if (t.interval !== null) t.due += t.interval;
          else timers.delete(id);
          try {
            if (typeof t.fn === "function") t.fn(...t.args);
          } catch {}
        }
      }
      if (!fired) break;
    }

    // 2. Sync CSS animations & Web Animations API to exact virtual timestamp
    if (document.getAnimations) {
      for (const anim of document.getAnimations()) {
        try {
          if (anim.playState !== "paused") anim.pause();
          anim.currentTime = vNow;
        } catch {}
      }
    }

    // 3. Optional artist seek hook if they chose to expose one; otherwise step native rAF queue
    if (typeof window.seekTo === "function") {
      window.seekTo(vNow / 1000);
    } else {
      const batch = Array.from(rafs.values());
      rafs.clear();
      for (const cb of batch) {
        try { cb(vNow); } catch {}
      }
    }
  };
})();
`;

async function main() {
  const args = parseArgs(process.argv);
  const inputPath = path.resolve(args.input);
  if (!fs.existsSync(inputPath)) {
    throw new Error(`Input HTML not found: ${inputPath}`);
  }
  const outMp4 = path.resolve(args.out);
  const totalFrames = Math.max(1, Math.ceil(args.duration * args.fps));
  const browserPath = findBrowser();
  const port = await findFreePort();
  const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), "bbs-rec-"));

  const browser = spawn(
    browserPath,
    [
      "--headless=new",
      "--disable-gpu",
      "--no-first-run",
      "--no-default-browser-check",
      "--hide-scrollbars",
      `--remote-debugging-port=${port}`,
      `--user-data-dir=${userDataDir}`,
      `--window-size=${args.width},${args.height}`,
      "about:blank",
    ],
    { stdio: "ignore" }
  );

  let cdp = null;
  let ffmpeg = null;
  try {
    const wsUrl = await waitForCdpTarget(port);
    cdp = new CdpClient(wsUrl);
    await cdp.connect();

    await cdp.send("Page.enable");
    await cdp.send("Emulation.setDeviceMetricsOverride", {
      width: args.width,
      height: args.height,
      deviceScaleFactor: 1,
      mobile: false,
    });
    await cdp.send("Page.addScriptToEvaluateOnNewDocument", {
      source: VIRTUAL_CLOCK_PRELOAD,
    });

    const loadDone = cdp.once("Page.loadEventFired");
    await cdp.send("Page.navigate", { url: pathToFileURL(inputPath).href });
    await loadDone;

    await cdp.send("Runtime.evaluate", {
      expression: "document.fonts ? document.fonts.ready.then(() => true) : true",
      awaitPromise: true,
    });

    fs.mkdirSync(path.dirname(outMp4), { recursive: true });
    const imgFormat = args.lossless ? "png" : "jpeg";
    ffmpeg = spawn(
      "ffmpeg",
      [
        "-y",
        "-f", "image2pipe",
        "-framerate", String(args.fps),
        "-vcodec", args.lossless ? "png" : "mjpeg",
        "-i", "-",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-crf", "15",
        "-preset", "fast",
        "-movflags", "+faststart",
        outMp4,
      ],
      { stdio: ["pipe", "ignore", "pipe"] }
    );
    let ffErr = "";
    ffmpeg.stderr.on("data", (d) => { ffErr += d.toString(); });

    const t0 = Date.now();
    const msPerFrame = 1000 / args.fps;
    for (let f = 0; f < totalFrames; f++) {
      const targetMs = f * msPerFrame;
      await cdp.send("Runtime.evaluate", {
        expression: `window.__stepVirtualTime(${targetMs.toFixed(4)})`,
      });
      const shot = await cdp.send("Page.captureScreenshot", {
        format: imgFormat,
        ...(args.lossless ? {} : { quality: 96 }),
        clip: { x: 0, y: 0, width: args.width, height: args.height, scale: 1 },
      });
      const buf = Buffer.from(shot.data, "base64");
      if (!ffmpeg.stdin.write(buf)) {
        await new Promise((r) => ffmpeg.stdin.once("drain", r));
      }
      if ((f + 1) % 150 === 0 || f === totalFrames - 1) {
        console.log(`[capture] ${f + 1}/${totalFrames} frames (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
      }
    }

    ffmpeg.stdin.end();
    const exitCode = await new Promise((resolve) => ffmpeg.on("close", resolve));
    if (exitCode !== 0) {
      throw new Error(`ffmpeg exited with code ${exitCode}:\n${ffErr}`);
    }
    const elapsed = ((Date.now() - t0) / 1000).toFixed(2);
    console.log(`[capture] done: ${outMp4} (${args.width}x${args.height}, ${totalFrames} frames @ ${args.fps}fps, took ${elapsed}s)`);
  } finally {
    if (cdp) cdp.close();
    try { browser.kill(); } catch {}
    setTimeout(() => {
      try { fs.rmSync(userDataDir, { recursive: true, force: true }); } catch {}
    }, 300);
  }
}

main().catch((err) => {
  console.error("[capture] ERROR:", err.message || err);
  process.exit(1);
});
