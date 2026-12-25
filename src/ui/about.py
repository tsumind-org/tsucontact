# -*- coding: utf-8 -*-
"""Hộp thoại Giới thiệu - ECOSYSTEM_IDENTITY mục 2.3 + 4.4.

Dấu hiệu, tên, phiên bản, liên kết trang chủ hệ sinh thái (ECOSYSTEM_URL)."""
from __future__ import annotations

from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices, QPixmap
from PySide6.QtWidgets import QDialog, QHBoxLayout, QLabel, QVBoxLayout

from src.app_info import APP_NAME, APP_VERSION, COPYRIGHT, DOWNLOAD_URL, ECOSYSTEM_URL, SUPPORT_URL
from src.i18n import tr
from src.services.tokens import Tokens
from src.ui.widgets import button, label
from src.utils.resource_path import resourcePath

# Chỉ mở đúng các địa chỉ cố định này - không bao giờ mở URL lấy từ dữ liệu người dùng.
_ALLOWED_URLS = {SUPPORT_URL: 'exit.product', ECOSYSTEM_URL: 'exit.home', DOWNLOAD_URL: 'exit.download'}


class ExternalLinkDialog(QDialog):
    """Hỏi trước khi mở trình duyệt (PRODUCT_POLICY 3.9): nút mặc định và focus ở Huỷ, Esc = Huỷ."""

    def __init__(self, t: Tokens, url: str, parent=None):
        super().__init__(parent)
        target, host = tr(_ALLOWED_URLS[url]), QUrl(url).host()
        title, body = tr('exit.title', target=target, host=host), tr('exit.body')
        self.setWindowTitle(title)
        self.setAccessibleName(title)
        self.setAccessibleDescription(f'{body} {url}')
        self.setModal(True)
        self.setFixedWidth(440)
        root = QVBoxLayout(self)
        root.setContentsMargins(t.space(6), t.space(6), t.space(6), t.space(6))
        root.setSpacing(t.space(4))
        root.addWidget(label(title, wrap=True))
        root.addWidget(label(body, 'secondary', wrap=True))
        address = QLabel(url.replace(host, f'<b>{host}</b>', 1))
        address.setTextFormat(Qt.TextFormat.RichText)
        address.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        address.setAccessibleName(url)
        root.addWidget(address)
        footer = QHBoxLayout()
        footer.addStretch(1)
        self.cancelButton = button(tr('exit.cancel'))
        self.cancelButton.setDefault(True)
        self.cancelButton.clicked.connect(self.reject)
        self.openButton = button(tr('exit.open', target=target), 'primary')
        self.openButton.setAutoDefault(False)
        self.openButton.clicked.connect(self.accept)
        for b in (self.cancelButton, self.openButton):
            b.setMinimumHeight(44)
            footer.addWidget(b)
        root.addLayout(footer)
        self.cancelButton.setFocus()


def openTrustedUrl(url: str, t: Tokens, parent=None) -> bool:
    if url not in _ALLOWED_URLS:
        return False
    if ExternalLinkDialog(t, url, parent).exec() != QDialog.DialogCode.Accepted:
        return False
    return QDesktopServices.openUrl(QUrl(url))


class AboutDialog(QDialog):
    def __init__(self, t: Tokens, parent=None):
        super().__init__(parent)
        self.setWindowTitle(tr('about.title'))
        self.setModal(True)
        self.setFixedWidth(440)
        root = QVBoxLayout(self)
        root.setContentsMargins(t.space(6), t.space(6), t.space(6), t.space(6))
        root.setSpacing(t.space(4))

        head = QHBoxLayout()
        head.setSpacing(t.space(4))
        logo = QLabel()
        pm = QPixmap(resourcePath('assets/icons/app-128.png'))
        pm.setDevicePixelRatio(2.0)
        logo.setPixmap(pm)
        logo.setAccessibleName(APP_NAME)
        titles = QVBoxLayout()
        titles.setSpacing(t.space(1))
        name = label(APP_NAME)
        name.setObjectName('brandName')
        titles.addWidget(name)
        titles.addWidget(label(tr('about.version', version=APP_VERSION), 'secondary'))
        titles.addStretch(1)
        head.addWidget(logo)
        head.addLayout(titles, 1)
        root.addLayout(head)

        root.addWidget(label(tr('about.description'), wrap=True))

        for text, url in ((tr('about.product'), SUPPORT_URL), (tr('about.ecosystem'), ECOSYSTEM_URL)):
            row = QHBoxLayout()
            row.addWidget(label(text, 'secondary'))
            row.addStretch(1)
            link = button(url.replace('https://', ''), 'link')
            link.setToolTip(url)
            link.clicked.connect(lambda _=False, u=url: openTrustedUrl(u, t, self))
            row.addWidget(link)
            root.addLayout(row)

        # Khối "Thuộc hệ sinh thái TsuMIND" (ECOSYSTEM_IDENTITY mục 4.4): logo ngang cao 32px, bản theo nền.
        variant = '-light' if t.theme == 'light' else ''
        eco = QPixmap(resourcePath(f'assets/brand/tsumind/tsumind-logo-horizontal{variant}-240w.png'))
        if not eco.isNull():
            ecoLogo = QLabel()
            ecoLogo.setPixmap(eco.scaledToHeight(32, Qt.TransformationMode.SmoothTransformation))
            ecoLogo.setAccessibleName('TsuMIND')
            root.addWidget(ecoLogo)
        root.addWidget(label(COPYRIGHT, 'muted'))
        footer = QHBoxLayout()
        footer.addStretch(1)
        close = button(tr('common.close'), 'primary')
        close.setDefault(True)
        close.clicked.connect(self.accept)
        footer.addWidget(close)
        root.addLayout(footer)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
