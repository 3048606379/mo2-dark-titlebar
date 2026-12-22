# MO2 Dark Title Bar

让 Mod Organizer 2 在 Windows 11 上使用深色标题栏（`#202020` + 白色文字），解决暗色主题下顶部标题栏仍是白色的问题。

## 效果

MO2 默认不向 Windows 请求深色标题栏，所以标题栏由系统绘制成浅色，QSS 主题无法修改它（参见 MO2 issue [#1815](https://github.com/ModOrganizer2/modorganizer/issues/1815)）。

本插件对 MO2 的每个顶层窗口调用 `DwmSetWindowAttribute`：

- `DWMWA_USE_IMMERSIVE_DARK_MODE = 1`
- `DWMWA_CAPTION_COLOR = #202020`
- `DWMWA_TEXT_COLOR = #FFFFFF`

标题栏颜色与 Clash Plus 的标题栏一致（`#202020`），对主窗口、对话框和工具窗口都生效。

## 安装

1. 下载 [`DarkTitleBar.py`](DarkTitleBar.py)（或直接下载本仓库 ZIP）
2. 放入 MO2 的 `plugins` 目录，例如 `E:\JIZIYU\plugins\DarkTitleBar.py`
   - 也可以在 MO2 菜单里打开 “打开 MO2 插件文件夹”
3. 重启 MO2

## 卸载

删除 `plugins\DarkTitleBar.py` 并重启 MO2 即可。

## 说明

- 只修改窗口标题栏，不改动 MO2 界面主题。
- 需要 Windows 11（build 22000 及以上）。
- 插件在 MO2 进程内运行，即使 MO2 以管理员权限启动也能生效。
- 无额外依赖，使用 MO2 自带的 PyQt6 与 `mobase`。

## 贡献者

- [DeepSeek](https://www.deepseek.com/) — AI 模型，参与插件代码编写
- [OpenCode](https://opencode.ai/) — AI 编程助手，协助开发、调试与发布

## 许可证

[GPL-3.0-or-later](LICENSE)
