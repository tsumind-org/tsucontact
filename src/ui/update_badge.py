# -*- coding: utf-8 -*-
"""Biểu tượng có huy hiệu "bản cũ" (APP_INTEGRITY 2.6): chậm một bản thì vàng, từ hai bản thì đỏ."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import QGuiApplication, QIcon, QPixmap

from src.i18n import tr
from src.utils.resource_path import resourcePath

ICON_SIZES = (16, 32, 64, 256)


def badgeLevel(behind: int) -> str | None:
    if behind <= 0:
        return None
    return 'warning' if behind == 1 else 'critical'


def badgeText(behind: int) -> str:
    level = badgeLevel(behind)
    return tr(f'update.badge.{level}') if level else ''


def _path(behind: int, size: int) -> str:
    hints = QGuiApplication.styleHints()  # giữ tham chiếu: PySide huỷ đối tượng con khi đối tượng cha tạm bị dọn
    access = hints.accessibility()
    suffix = '-hc' if access.contrastPreference() == Qt.ContrastPreference.HighContrast else ''
    return resourcePath(f'assets/icons-update/app-{badgeLevel(behind)}{suffix}-{size}.png')


def appIcon(behind: int) -> QIcon:
    """Biểu tượng cửa sổ, Windows dùng cho cả thanh tiêu đề lẫn nút thanh tác vụ."""
    if badgeLevel(behind) is None:
        return QIcon(QPixmap(resourcePath('assets/icons/app-256.png')))
    icon = QIcon()
    for size in ICON_SIZES:
        icon.addPixmap(QPixmap(_path(behind, size)))
    return icon


def badgedLogo(behind: int) -> QPixmap:
    pixmap = QPixmap(_path(behind, 64) if badgeLevel(behind) else resourcePath('assets/icons/app-64.png'))
    pixmap.setDevicePixelRatio(1.0)
    return pixmap
