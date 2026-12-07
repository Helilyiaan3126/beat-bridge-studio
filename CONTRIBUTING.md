# 贡献指南

按 [README](README.md) 配置 Windows 制作环境。在独立分支修改工具或节目。工具代码放在 `tools/`，命令行入口为 `studio.py`。节目素材和节奏案放在对应的 `projects/<项目>/`，渲染产物写入该项目的 `out/`。

提交前在仓库根目录运行：

```powershell
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
git diff --check
```

使用 GitHub noreply 提交邮箱。新增素材时说明来源及授权；便携程序、SoundFont 和渲染成品留在本地。拉取请求请说明改动影响哪个命令或节目、如何复现和实际运行了哪些检查。
