# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026 3048606379
"""Use the Windows 11 dark title bar (#202020, same as Clash Plus) for MO2 windows."""

import ctypes
import sys
from ctypes import wintypes

import mobase
from PyQt6.QtCore import QEvent, QObject, Qt
from PyQt6.QtWidgets import QApplication, QWidget

DWMWA_USE_IMMERSIVE_DARK_MODE = 20
DWMWA_CAPTION_COLOR = 35
DWMWA_TEXT_COLOR = 36

CAPTION_COLOR = 0x00202020  # COLORREF for RGB(32, 32, 32) -> #202020
TEXT_COLOR = 0x00FFFFFF
MARKER = "darkTitleBarApplied"


class DarkTitleBarEventFilter(QObject):
    def __init__(self, plugin):
        super().__init__(plugin.application)
        self.plugin = plugin

    def eventFilter(self, watched, event):
        if (
            isinstance(watched, QWidget)
            and watched.isWindow()
            and event.type()
            in (
                QEvent.Type.Show,
                QEvent.Type.StyleChange,
                QEvent.Type.PaletteChange,
            )
        ):
            self.plugin.update_window(watched)
        return False


class DarkTitleBar(mobase.IPlugin):
    def __init__(self):
        super().__init__()
        self.application = None
        self.set_attribute = None
        self.event_filter = None

    def init(self, organizer):
        if sys.platform != "win32":
            return False
        if sys.getwindowsversion().platform_version[2] < 22000:
            return False
        self.application = QApplication.instance()
        if self.application is None:
            return False
        self.set_attribute = ctypes.windll.dwmapi.DwmSetWindowAttribute
        self.set_attribute.argtypes = (
            wintypes.HWND,
            wintypes.DWORD,
            ctypes.c_void_p,
            wintypes.DWORD,
        )
        self.set_attribute.restype = ctypes.c_long
        organizer.onUserInterfaceInitialized(self.start)
        return True

    def start(self, window):
        self.event_filter = DarkTitleBarEventFilter(self)
        self.application.installEventFilter(self.event_filter)
        self.refresh_windows()

    def set_int(self, window, attribute, value):
        v = ctypes.c_int(value)
        result = self.set_attribute(
            wintypes.HWND(int(window.winId())),
            attribute,
            ctypes.byref(v),
            ctypes.sizeof(v),
        )
        return result >= 0

    def update_window(self, window):
        if not window.isVisible() or window.windowType() not in (
            Qt.WindowType.Window,
            Qt.WindowType.Dialog,
            Qt.WindowType.Tool,
        ):
            return
        if window.property(MARKER):
            return
        if not self.set_int(window, DWMWA_USE_IMMERSIVE_DARK_MODE, 1):
            return
        self.set_int(window, DWMWA_CAPTION_COLOR, CAPTION_COLOR)
        self.set_int(window, DWMWA_TEXT_COLOR, TEXT_COLOR)
        window.setProperty(MARKER, True)

    def refresh_windows(self):
        for window in self.application.topLevelWidgets():
            self.update_window(window)

    def name(self):
        return "Dark Title Bar"

    def author(self):
        return "3048606379"

    def description(self):
        return "Dark Windows 11 title bar (#202020) for MO2 windows."

    def version(self):
        return mobase.VersionInfo(1, 0, 0)

    def settings(self):
        return []

    def enabledByDefault(self):
        return True


def createPlugin():
    return DarkTitleBar()
