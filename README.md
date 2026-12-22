# MO2 Dark Title Bar

为 Mod Organizer 2 在 Windows 11 上启用深色标题栏（`#202020` 背景 + 白色文字），解决暗色主题下标题栏仍是白色的问题。

## 效果

MO2 默认不会向 Windows 请求深色标题栏，因此标题栏由系统按浅色绘制；QSS 主题只能修改界面本身，无法改变原生标题栏（参见 MO2 issue [#1815](https://github.com/ModOrganizer2/modorganizer/issues/1815)）。

启用插件后，MO2 的主窗口、对话框和工具窗口都会使用统一的深色标题栏，颜色与 Clash Plus 的标题栏一致（`#202020`）。

## 工作原理

插件对 MO2 的每个顶层窗口调用 `DwmSetWindowAttribute`，设置以下属性：

| 属性 | 值 |
| --- | --- |
| `DWMWA_USE_IMMERSIVE_DARK_MODE` | `1` |
| `DWMWA_CAPTION_COLOR` | `#202020` |
| `DWMWA_TEXT_COLOR` | `#FFFFFF` |

## 环境要求

- Windows 11（build 22000 及以上）
- Mod Organizer 2 v2.5.2（其他 2.5.x 版本通常也可以）

## 安装

1. 获取本仓库中的 [`DarkTitleBar.py`](DarkTitleBar.py)。
2. 将文件复制到 MO2 的 `plugins` 目录，例如 `E:\JIZIYU\plugins\DarkTitleBar.py`。
   - 也可以在 MO2 菜单中点击「打开 MO2 插件文件夹」快速定位。
3. 重启 MO2。

## 卸载

删除 `plugins\DarkTitleBar.py`，然后重启 MO2。

## 说明

- 单文件插件，无额外依赖，使用 MO2 自带的 PyQt6 与 `mobase`。
- 仅修改窗口标题栏，不改动 MO2 的界面主题。
- 插件在 MO2 进程内运行，因此即使 MO2 以管理员权限启动也能生效。

## 许可证

[GPL-3.0-or-later](LICENSE)
