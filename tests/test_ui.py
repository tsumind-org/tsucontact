# -*- coding: utf-8 -*-
"""Kiểm thử giao diện PySide6 trọn kịch bản người dùng. Chạy offscreen, không cần màn hình.

Kịch bản: mở app -> nạp CSV -> tự ghép cột + tự kiểm tra -> lọc / tìm / phân trang ->
xuất vCard -> xuất báo cáo lỗi -> đổi chủ đề, ngôn ngữ -> tệp hỏng không làm sập app.
"""
from __future__ import annotations

import csv
import time

import pytest

pytest.importorskip('PySide6')

from PySide6.QtWidgets import QApplication, QFileDialog  # noqa: E402

from src.services.settings import THEMES, Settings  # noqa: E402
from src.services.tokens import loadTokens  # noqa: E402
from src.ui.preview import pageWindow  # noqa: E402
from tests.fixtures.make_samples import main as makeSamples  # noqa: E402
from tests.vcard_reader import parseVcards  # noqa: E402


@pytest.fixture(scope='module')
def app():
    instance = QApplication.instance() or QApplication([])
    instance.setStyle('Fusion')
    return instance


@pytest.fixture
def samples(tmp_path):
    makeSamples(str(tmp_path))
    return tmp_path


@pytest.fixture
def window(app, tmp_path):
    from src.ui.main_window import MainWindow
    settings = Settings(str(tmp_path / 'settings.json'))
    settings.set('language', 'vi')   # câu chữ trong test viết bằng tiếng Việt, không phụ thuộc locale máy CI
    w = MainWindow(settings)
    w.show()
    yield w
    w.close()
    w.deleteLater()
    app.processEvents()


def waitIdle(app, w, timeout=20.0):
    deadline = time.time() + timeout
    while time.time() < deadline:
        app.processEvents()
        if w.task is None and not w.revalidateTimer.isActive():
            for _ in range(5):
                app.processEvents()
            return
        time.sleep(0.01)
    raise AssertionError('tác vụ nền không xong kịp')


def loadSample(app, w, samples, name='mau-1200-utf8.csv'):
    w.loadCsv(str(samples / name))
    waitIdle(app, w)
    waitIdle(app, w)


@pytest.mark.parametrize('current,last,expected', [
    (1, 5, [1, 2, 3, 4, 5]),
    (1, 120, [1, 2, 3, 4, 5, None, 120]),
    (60, 120, [1, None, 59, 60, 61, None, 120]),
    (120, 120, [1, None, 116, 117, 118, 119, 120]),
])
def test_toi_da_bay_o_phan_trang(current, last, expected):
    assert pageWindow(current, last) == expected


def test_man_dau_cong_cu_roi_sang_bo_cuc_lam_viec(app, window, samples):
    # Bố cục cong-cu (tsumind-standards v5.0.0): chưa có tệp thì chỉ có vùng kéo thả căn giữa; nạp xong sang 3 bước
    assert window.stack.currentIndex() == 0
    assert window.startZone.isVisible() and window.startZone.browseButton.property('variant') == 'primary'
    assert not window.previewCard.isVisible()
    loadSample(app, window, samples)
    assert window.stack.currentIndex() == 1
    assert window.previewCard.isVisible()


def test_nap_csv_tu_ghep_cot_va_kiem_tra(app, window, samples):
    loadSample(app, window, samples)
    mapping = window.mappingPanel.mapping()
    assert mapping['name'] == 'Họ và tên' and mapping['number'] == 'Số điện thoại'
    assert mapping['title'] == 'Chức vụ' and mapping['address'] is None
    s = window.summary
    assert (s.total, s.ok, s.warning, s.error) == (1200, 1194, 4, 2)
    assert window.exportButton.isEnabled() and window.reportButton.isEnabled()
    assert window.preview.summaryLabel.text() == '1-10 / 1.200'


def test_bo_ghep_truong_bat_buoc_thi_khong_xuat_duoc(app, window, samples):
    loadSample(app, window, samples)
    window.mappingPanel.combos['number'].setCurrentIndex(0)
    waitIdle(app, window)
    assert window.summary is None
    assert not window.exportButton.isEnabled()
    assert window.mappingPanel.combos['number'].property('invalid') is True


def test_loc_tim_khong_dau_va_doi_co_trang(app, window, samples):
    loadSample(app, window, samples)
    p = window.preview
    p._setStatusFilter('error')
    assert len(p.filtered) == 2
    p._setStatusFilter('all')
    p.goToPage(5)  # bản ghi đầu đang thấy là bản ghi thứ 41
    p.pageSizeBox.setCurrentIndex(2)  # 50 / trang
    assert p.page == 1 and p.pageSize == 50  # 41 nằm ở trang 1 khi 50 / trang
    p.goToPage(3)
    p.pageSizeBox.setCurrentIndex(0)  # về 10: bản ghi 101 -> trang 11
    assert p.page == 11
    target = window.records[100].values['name']
    p.searchBox.setText(target.upper().replace('Ễ', 'E'))
    p._applySearch()
    assert any(r.values['name'] == target for r in p.filtered)
    assert window.settings.get('pagesize.preview') == 10


def test_xuat_vcard_dung_so_lien_he_va_khong_bi_chen(app, window, samples, tmp_path, monkeypatch):
    loadSample(app, window, samples)
    out = tmp_path / 'ket-qua.vcf'
    monkeypatch.setattr(QFileDialog, 'getSaveFileName', staticmethod(lambda *a, **k: (str(out), '')))
    window.exportVcard()
    waitIdle(app, window)
    cards = parseVcards(out.read_bytes().decode('utf-8'))
    assert len(cards) == window.summary.exportable == 1198
    allTels = [v for card in cards for name, _, v in card if name == 'TEL']
    assert '19001234' not in allTels
    assert not any(v == 'Gia mao' for card in cards for name, _, v in card if name == 'FN')
    assert window.toast.isVisible()


def test_xuat_bao_cao_vo_hieu_cong_thuc(app, window, samples, tmp_path, monkeypatch):
    loadSample(app, window, samples)
    out = tmp_path / 'bao-cao.csv'
    monkeypatch.setattr(QFileDialog, 'getSaveFileName', staticmethod(lambda *a, **k: (str(out), '')))
    window.preview  # noqa: B018
    window.exportReport()
    waitIdle(app, window)
    with open(out, encoding='utf-8-sig', newline='') as f:
        rows = list(csv.reader(f))
    assert rows[0][0] == 'Dòng'
    assert len(rows) - 1 == 6
    assert not any(cell.startswith('=') for row in rows[1:] for cell in row)


def test_khong_ghi_de_tep_nguon(app, window, samples, monkeypatch):
    loadSample(app, window, samples)
    source = str(samples / 'mau-1200-utf8.csv')
    monkeypatch.setattr(QFileDialog, 'getSaveFileName', staticmethod(lambda *a, **k: (source, '')))
    window.exportReport()
    waitIdle(app, window)
    with open(source, encoding='utf-8-sig') as f:
        assert f.readline().startswith('Họ và tên')


def test_tep_hong_bao_loi_khong_sap(app, window, tmp_path):
    bad = tmp_path / 'gia.csv'
    bad.write_bytes(b'PK\x03\x04\x00\x00binary')
    window.loadCsv(str(bad))
    waitIdle(app, window)
    assert window.data is None
    assert window.toast.isVisible()
    assert 'xlsx' in window.toast.textLabel.text()


def test_o_trang_hien_tai_to_nen_primary(app, window, samples):
    from PySide6.QtGui import QColor
    from PySide6.QtWidgets import QToolButton
    loadSample(app, window, samples, 'mau-60-cham-phay.csv')
    current = next(b for b in window.preview.pagerHost.findChildren(QToolButton) if b.property('current'))
    image = window.grab().toImage()
    center = current.mapTo(window, current.rect().center())
    pixel = image.pixelColor(center.x() - 8, center.y())
    assert pixel.name() == QColor(window.tokens.color('primary')).name()


def test_doi_chu_de_va_ngon_ngu(app, window, samples):
    loadSample(app, window, samples, 'mau-60-cham-phay.csv')
    for theme in THEMES:
        window.setTheme(theme)
        app.processEvents()
    assert window.settings.get('theme') == THEMES[-1]
    window.setLanguageCode('en')
    assert window.exportButton.text() == 'Export vCard'
    assert 'semicolon' in window.fileMetaLabel.text()
    window.setLanguageCode('vi')
    assert window.exportButton.text() == 'Xuất vCard'


@pytest.mark.parametrize(('scheme', 'expected'), [('Light', 'light'), ('Dark', 'dark')])
def test_giao_dien_he_thong_dung_bang_mau_muc_1_4(app, tmp_path, monkeypatch, scheme, expected):
    # PRODUCT_POLICY mục 1.4: máy mới (chưa có settings.json) + hệ thống sáng/tối => đúng bảng màu.
    # Nền offscreen của CI không có sắc độ hệ thống => giả lập giá trị hệ điều hành trả về.
    from PySide6.QtCore import Qt

    from src.ui import theme
    from src.ui.main_window import MainWindow
    monkeypatch.setattr(theme, 'systemColorScheme', lambda: getattr(Qt.ColorScheme, scheme))
    w = MainWindow(Settings(str(tmp_path / 'moi.json')))
    assert w.settings.get('theme') == 'system'
    assert w.themeName == expected
    assert w.tokens.color('bg-base') == loadTokens(expected).color('bg-base')
    w.close()
    w.deleteLater()
    app.processEvents()


@pytest.mark.parametrize('theme', THEMES)
def test_gioi_thieu_co_khoi_he_sinh_thai_tsumind(app, theme):
    # TM7 (ECOSYSTEM_IDENTITY mục 4.4): hộp Giới thiệu có logo ngang TsuMIND đúng bản nền, tên TsuContact, bản quyền
    # TsuMIND; mọi liên kết vẫn nằm trong danh sách cho phép (không mở URL tuỳ ý).
    from PySide6.QtWidgets import QLabel

    from src.app_info import APP_NAME, COPYRIGHT, ECOSYSTEM_URL, SUPPORT_URL
    from src.ui.about import AboutDialog

    dlg = AboutDialog(loadTokens(theme))
    try:
        labels = dlg.findChildren(QLabel)
        eco = [w for w in labels if w.accessibleName() == 'TsuMIND']
        assert len(eco) == 1 and not eco[0].pixmap().isNull() and eco[0].pixmap().height() == 32
        texts = {w.text() for w in labels}
        assert APP_NAME == 'TsuContact' and APP_NAME in texts and COPYRIGHT in texts
        assert 'TsuMIND' in COPYRIGHT
    finally:
        dlg.deleteLater()
    assert ECOSYSTEM_URL == 'https://tsumind.com' and SUPPORT_URL.startswith('https://contact.')


@pytest.mark.parametrize('accept', [False, True])
def test_mo_trinh_duyet_phai_qua_xac_nhan(app, monkeypatch, accept):
    # PRODUCT_POLICY 3.9: Huỷ thì không mở; đồng ý thì mở đúng một lần; ngoài danh sách thì không hỏi, không mở.
    from PySide6.QtWidgets import QDialog

    from src.app_info import ECOSYSTEM_URL, SUPPORT_URL
    from src.ui import about

    opened, asked = [], []
    monkeypatch.setattr(about.QDesktopServices, 'openUrl', lambda u: opened.append(u.toString()) or True)

    def fakeExec(self):
        assert len(opened) == (len(asked) if accept else 0)   # đang hỏi thì địa chỉ này chưa mở
        assert self.cancelButton.isDefault() and not self.openButton.isDefault()
        asked.append(self.windowTitle())
        return QDialog.DialogCode.Accepted if accept else QDialog.DialogCode.Rejected
    monkeypatch.setattr(about.ExternalLinkDialog, 'exec', fakeExec)

    t = loadTokens('light')
    for bad in ('https://evil.example', 'https://github.com/tsumind-org/tsucontact', 'http://tsumind.com', 'https://tsumind.com.evil.vn'):
        assert about.openTrustedUrl(bad, t) is False
    assert asked == [] and opened == []
    for url in (ECOSYSTEM_URL, SUPPORT_URL):
        assert about.openTrustedUrl(url, t) is accept
    assert len(asked) == 2 and opened == ([ECOSYSTEM_URL, SUPPORT_URL] if accept else [])


def test_khong_con_loi_keu_goi_ung_ho_va_lien_ket_github():
    # ADR-0046, ADR-0047 bộ quy ước.
    import re
    from pathlib import Path

    for f in Path(__file__).resolve().parent.parent.joinpath('src').rglob('*.py'):
        assert not re.search(r'ung-ho|donat|[Ủủ]ng hộ|github\.com', f.read_text(encoding='utf-8'), re.I), f.name
