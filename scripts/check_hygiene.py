"""Check working copies of tracked and non-ignored files before publishing."""
import argparse
import os
from pathlib import Path
import re
import subprocess

MAX_BYTES = 5 * 1024 * 1024
LOCAL_MEDIA = {".exe", ".dll", ".sf2", ".mp4", ".mp3", ".wav", ".mid"}
RULES = {
    "absolute drive path": re.compile(rb"(?i)\b[a-z]:[/\\]"),
    "private IPv4 address": re.compile(
        rb"\b(?:10\.\d+|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d+\.\d+\b"
    ),
    "private key": re.compile(rb"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----"),
    "token": re.compile(rb"\b(?:gh[pousr]_|github_pat_|sk-(?:proj-)?)[A-Za-z0-9_-]{20,}"),
    "credential assignment": re.compile(
        rb"""(?i)\b(?:api[_-]?key|password|access[_-]?token)\s*[:=]\s*["'][^"'\r\n]{4,}["']"""
    ),
}


def findings(path):
    if path.is_symlink():
        # Inspect the link itself without opening a target outside the repository.
        data = os.fsencode(os.readlink(path))
    else:
        if path.stat().st_size > MAX_BYTES:
            yield "larger than 5 MiB"
            return
        if path.suffix.lower() in LOCAL_MEDIA | {".pem", ".key", ".pfx"} or (
            path.name.lower() == ".env" or path.name.lower().startswith(".env.")
        ):
            yield "local binary or credential file"
            return
        data = path.read_bytes()
    if b"\0" in data:
        return
    for number, line in enumerate(data.splitlines(), 1):
        for label, pattern in RULES.items():
            if pattern.search(line):
                yield f"line {number}: {label}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    root = parser.parse_args().root.resolve()
    names = subprocess.check_output(
        ["git", "-C", str(root), "ls-files", "--cached", "--others", "--exclude-standard", "-z"]
    )
    scanned = issues = 0
    for raw in names.split(b"\0"):
        if not raw:
            continue
        name = os.fsdecode(raw)
        path = root / name
        if not path.is_symlink() and not path.exists():
            continue
        scanned += 1
        for issue in findings(path):
            print(f"{name}: {issue}")
            issues += 1
    print(f"{scanned} files scanned, {issues} issues")
    return int(bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())
