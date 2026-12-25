# -*- coding: utf-8 -*-
"""Màn khoá khi có bản mới (APP_INTEGRITY 2.2): đúng hai nút, không có lối bỏ qua. Cửa sổ vẫn thu nhỏ và đóng được."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget

from src.app_info import APP_VERSION
from src.i18n import tr
from src.services.tokens import Tokens
from src.ui.widgets import Card, button, label


class UpdateLockPage(QWidget):
    def __init__(self, t: Tokens, parent=None):
        super().__init__(parent)
        self.setObjectName('page')
        self.version = ''
        self.card = Card(t)
        self.card.setFixedWidth(520)
        self.body = label(wrap=True)
        self.status = label(role='secondary', wrap=True)
        self.updateButton = button(variant='primary')
        self.exportButton = button()
        row = QHBoxLayout()
        row.setSpacing(t.space(3))
        for b in (self.updateButton, self.exportButton):
            b.setMinimumHeight(44)
            row.addWidget(b)
        for item in (self.body, self.status):
            self.card.body.addWidget(item)
        self.card.body.addLayout(row)
        root = QVBoxLayout(self)
        root.addWidget(self.card, 0, Qt.AlignmentFlag.AlignCenter)
        self.retranslate()

    def setVersion(self, version: str) -> None:
        self.version = version
        self.retranslate()

    def showStatus(self, text: str) -> None:
        self.status.setText(text)

    def retranslate(self) -> None:
        self.card.setTitle(tr('update.title'))
        self.body.setText(tr('update.body', new=self.version, old=APP_VERSION))
        self.updateButton.setText(tr('update.now'))
        self.exportButton.setText(tr('update.export'))
        self.setAccessibleName(tr('update.title'))
        self.setAccessibleDescription(self.body.text())
