# -*- coding: utf-8 -*-
"""Cổng bắt buộc cập nhật (APP_INTEGRITY mục 2, 6): kiểm bản kê, quyết định khoá và màn khoá."""
from __future__ import annotations

import base64
import json
import time
from pathlib import Path

import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

from src.app_info import APP_VERSION
from src.services import update_gate as ug

PRIVATE = Ed25519PrivateKey.generate()


def b64(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).decode('ascii').rstrip('=')


KEYS = {'thu': b64(PRIVATE.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw))}
NEW = {'latest': '99.12.3199', 'min': '26.1.0101'}


def signed(channels: dict, issued: int | None = None, life: int = 86400, header: dict | None = None,
           **extra) -> tuple[bytes, str]:
    issued = int(time.time()) if issued is None else issued
    payload = json.dumps({'v': 1, 'issued_at': issued, 'expires_at': issued + life,
                          'products': {'tsucontact': {'channels': channels}}, **extra}).encode()
    head = b64(json.dumps(header or {'alg': 'EdDSA', 'kid': 'thu'}).encode())
    return payload, f'{head}..{b64(PRIVATE.sign(f"{head}.{b64(payload)}".encode()))}'


def gate(tmp_path, fetch, version='26.12.2501', channel='github', clock=time.time) -> ug.UpdateGate:
    return ug.UpdateGate(str(tmp_path / 'versions.json'), version, channel, fetch, KEYS, clock)


def offline():
    raise OSError('mất mạng')


# ---------------------------------------------------------------- bản kê
@pytest.mark.parametrize('older, newer', [
    ('26.12.2501', '26.12.2502'), ('26.9.3001', '26.10.0101'), ('26.12.3101', '27.1.0101'),
    ('26.12.2501-beta.2', '26.12.2501-beta.10'), ('26.12.2501-beta.9', '26.12.2501-rc.1'),
    ('26.12.2501-rc.1', '26.12.2501'),
])
def test_thuTuPhienBan(older, newer):
    assert ug.parseVersion(older) < ug.parseVersion(newer)


@pytest.mark.parametrize('bad', ['', 'v26.12.2501', '26.12.2501+7', '26.13.0101', '26.12.2501\n', '٢٦.12.2501', None])
def test_phienBanSaiKhuon(bad):
    assert ug.parseVersion(bad) is None


def test_phienBanAppDungKhuon_congCoHieuLuc(tmp_path):
    assert ug.UpdateGate(str(tmp_path / 'x')).isActive


def test_banKeThatDaKy_khoaGhimDocDuoc():
    base = Path(__file__).parent / 'fixtures' / 'versions-20261225.json'
    payload, signature = base.read_bytes(), base.with_name(base.name + '.sig').read_text('ascii')
    manifest = ug.verifyManifest(payload, signature, json.loads(payload)['issued_at'] + 60)
    assert 'tsudisk' in manifest.products
    with pytest.raises(ug.ManifestError):
        ug.verifyManifest(payload.replace(b'2', b'3', 1), signature, manifest.issuedAt + 60)


@pytest.mark.parametrize('payload, signature', [
    signed({}, issued=int(time.time()) - 90000), signed({}, issued=int(time.time()) + 7200), signed({}, life=8 * 86400),
    signed({}, header={'alg': 'none', 'kid': 'thu'}), signed({}, header={'alg': 'EdDSA', 'kid': 'la'}),
    signed({}, header={'alg': 'EdDSA', 'kid': ['thu']}), signed({}, v=2), signed({}, products=[]),
    (signed({})[0], 'a.b.c'), (signed({})[0], signed({})[1][:-8]), (b'x' * (ug.MAX_BYTES + 1), signed({})[1]),
])
def test_banKeHongBiTuChoi(payload, signature):
    with pytest.raises(ug.ManifestError):
        ug.verifyManifest(payload, signature, time.time(), KEYS)


def test_chiXetDungKenhVaNenTang(tmp_path):
    channels = {'github': {**NEW, 'platforms': {'windows': {'latest': '26.12.2501'}}}, 'scoop': NEW}
    fetch = lambda: signed(channels)  # noqa: E731
    assert gate(tmp_path, fetch).check() is None
    assert gate(tmp_path, fetch, channel='scoop').check() == '99.12.3199'
    assert gate(tmp_path, fetch, channel='winget').check() is None


def test_banThuNhanLatestPre_banChinhThucThiKhong(tmp_path):
    fetch = lambda: signed({'github': {'latest': '26.12.2401', 'latest_pre': '26.12.2502-beta.1'}})  # noqa: E731
    assert gate(tmp_path, fetch).check() is None
    assert gate(tmp_path, fetch, version='26.12.2501-beta.1').check() == '26.12.2502-beta.1'


# ---------------------------------------------------------------- quyết định khoá
def test_matMang_dungBanDem_roiKhongKhoaKhiHetHan(tmp_path):
    assert gate(tmp_path, offline).check() is None
    assert gate(tmp_path, lambda: signed({'github': NEW})).check() == '99.12.3199'
    assert gate(tmp_path, offline).check() == '99.12.3199'
    assert gate(tmp_path, offline, clock=lambda: time.time() + 8 * 86400).check() is None


def test_banDemBiSua_boQua(tmp_path):
    gate(tmp_path, lambda: signed({'github': NEW})).check()
    path = tmp_path / 'versions.json'
    path.write_text(path.read_text()[:-20] + '"}')
    assert gate(tmp_path, offline).check() is None


def test_phatLaiBanKeCu_khongMoKhoa(tmp_path):
    now = int(time.time())
    g = gate(tmp_path, lambda: signed({'github': NEW}, issued=now))
    assert g.check()
    g._fetch = lambda: signed({}, issued=now - 600)
    assert g.check() == '99.12.3199'
    g._fetch = lambda: signed({}, issued=now + 60)  # máy chủ hạ `latest`
    assert g.check() is None


@pytest.mark.parametrize('path, channel', [
    (r'C:\Users\a\scoop\apps\tsucontact\current\tsucontact.exe', 'scoop'),
    (r'C:\Users\a\AppData\Local\Microsoft\WinGet\Packages\tsumind.TsuContact_x\tsucontact.exe', 'winget'),
    (r'C:\Users\a\AppData\Local\Programs\TsuMIND\TsuContact\tsucontact.exe', 'github'),
])
def test_nhanKenhTheoThuMuc(path, channel):
    assert ug.installChannel(path) == channel


# ---------------------------------------------------------------- màn khoá
@pytest.fixture
def openWindow(tmp_path):
    pytest.importorskip('PySide6')
    from PySide6.QtWidgets import QApplication

    from src.services.settings import Settings
    from src.ui.main_window import MainWindow
    app = QApplication.instance() or QApplication([])
    windows = []

    def make(fetch):
        window = MainWindow(Settings(str(tmp_path / 'settings.json')), gate(tmp_path, fetch))
        windows.append(window)
        window.setLanguageCode('vi')
        window.show()
        done = []
        window.updateChecked.connect(lambda: done.append(1))
        window.checkUpdate()
        limit = time.time() + 10
        while not done and time.time() < limit:
            app.processEvents()
        app.processEvents()
        assert done
        return window

    yield make
    for window in windows:
        window.close()


def test_coBanMoiChuaDuoiMucToiThieu_vanKhoa_khongCoNutBoQua(openWindow):
    from PySide6.QtWidgets import QAbstractButton
    window = openWindow(lambda: signed({'github': NEW}))
    assert window.pages.currentWidget() is window.lockPage
    assert '99.12.3199' in window.lockPage.body.text() and APP_VERSION in window.lockPage.body.text()
    visible = [b.text() for b in window.findChildren(QAbstractButton) if b.isVisible()]
    assert visible == ['Cập nhật ngay', 'Xuất dữ liệu']
    assert not any(s.isEnabled() for s in window.shortcuts)


@pytest.mark.parametrize(('entry', 'behind'), [
    ({'latest': '99.12.3199', 'recent': ['99.12.3199', APP_VERSION]}, 1),
    ({'latest': '99.12.3199', 'recent': ['99.12.3199', '99.12.3101', APP_VERSION]}, 2),
    ({'latest': '99.12.3199'}, 1),
    ({'latest': '99.12.3199', 'recent': ['99.12.3101', '99.12.3001']}, 1),
    ({'latest': '99.12.3199', 'recent': ['99.12.3199', '99.12.3101', '99.12.3101']}, 1),
    ({'latest': '99.12.3199', 'recent': ['99.12.3199', '99.12.3101', 7]}, 1),
    ({'platforms': {'windows': {'latest': '99.12.3199', 'recent': ['99.12.3199', '99.12.3101']}}}, 2),
    ({'latest': APP_VERSION, 'recent': [APP_VERSION]}, 0),
])
def test_demSoBanCham(entry, behind):
    payload, signature = signed({'github': entry})
    manifest = ug.verifyManifest(payload, signature, time.time(), KEYS)
    assert manifest.behind(APP_VERSION, 'tsucontact', 'github', 'windows') == behind


def test_huyHieuBanCu_doiBieuTuong_coNhan_roiGoKhiMoKhoa(openWindow):
    # Số bản của cổng trong `openWindow` là 26.12.2501 (không theo APP_VERSION), nên bản kê ở đây dùng đúng số đó.
    from src.ui.update_badge import ICON_SIZES, appIcon
    replies = [signed({'github': {**NEW, 'recent': ['99.12.3199', '99.12.3101', '26.12.2501']}})]
    window = openWindow(lambda: replies[-1])
    assert window.lockPage.logo.accessibleName() == 'Đã cũ nhiều phiên bản - cần cập nhật ngay'
    assert sorted(s.width() for s in window.windowIcon().availableSizes()) == list(ICON_SIZES)
    none, one, many = (appIcon(n).pixmap(64, 64).toImage() for n in (0, 1, 2))
    assert none != one != many != none
    replies.append(signed({'github': {'latest': '26.12.2501'}}, issued=int(time.time()) + 1))
    window.gate.check()
    window._applyUpdateLock()
    assert not window.isLocked
    assert [s.width() for s in window.windowIcon().availableSizes()] == [256]


def test_nutXuat_chuaCoDanhBa_noiRo_coDanhBa_ghiTep(openWindow, tmp_path, monkeypatch):
    from PySide6.QtWidgets import QApplication, QFileDialog

    from tests.fixtures.make_samples import main as makeSamples
    channels = {}
    window = openWindow(lambda: signed(channels))
    window.gate.required = '99.12.3199'
    window._applyUpdateLock()
    window.lockPage.exportButton.click()
    assert 'không lưu danh bạ' in window.lockPage.status.text()
    window.gate.required = None
    window._applyUpdateLock()

    makeSamples(str(tmp_path))
    source = next(p for p in sorted(tmp_path.glob('*.csv')))
    window.loadCsv(str(source))

    def wait(ready):
        limit = time.time() + 20
        while not ready() and time.time() < limit:
            QApplication.instance().processEvents()
        assert ready()

    wait(lambda: window.exportButton.isEnabled())
    window.gate.required = '99.12.3199'
    window._applyUpdateLock()
    target = tmp_path / 'ra.vcf'
    monkeypatch.setattr(QFileDialog, 'getSaveFileName', lambda *a, **k: (str(target), ''))
    window.lockPage.exportButton.click()
    wait(lambda: 'ra.vcf' in window.lockPage.status.text())
    assert target.stat().st_size > 0


def test_nutCapNhat_moDungTrangTai(openWindow, monkeypatch):
    from src.ui import about, main_window
    window = openWindow(lambda: signed({'github': NEW}))
    opened = []
    monkeypatch.setattr(main_window, 'openTrustedUrl', lambda url, *a: opened.append(url))
    window.lockPage.updateButton.click()
    assert opened == [main_window.DOWNLOAD_URL] and opened[0] in about._ALLOWED_URLS


def test_matMang_dungBinhThuong_roiMoKhoaKhiHetYeuCau(openWindow):
    window = openWindow(offline)
    assert window.pages.currentIndex() == 0 and all(s.isEnabled() for s in window.shortcuts)
    window.gate.required = '99.12.3199'
    window._applyUpdateLock()
    assert window.pages.currentIndex() == 1
    window.gate.required = None
    window._applyUpdateLock()
    assert window.pages.currentIndex() == 0 and all(s.isEnabled() for s in window.shortcuts)


def test_hopChonTepMoTruocKhiKhoa_khongNapDuoc(openWindow, tmp_path, monkeypatch):
    from PySide6.QtWidgets import QFileDialog

    from tests.fixtures.make_samples import main as makeSamples
    window = openWindow(offline)
    makeSamples(str(tmp_path))
    source = next(p for p in sorted(tmp_path.glob('*.csv')))

    def choose(*args, **kwargs):  # app bị khoá trong lúc hộp chọn tệp đang mở
        window.gate.required = '99.12.3199'
        window._applyUpdateLock()
        return str(source), ''

    monkeypatch.setattr(QFileDialog, 'getOpenFileName', choose)
    window.browseCsv()
    assert window.task is None and window.data is None


def test_moLai_daBietCoBanMoi_khoaNgayKhongChoMang(tmp_path):
    pytest.importorskip('PySide6')
    import threading

    from PySide6.QtWidgets import QApplication

    from src.services.settings import Settings
    from src.ui.main_window import MainWindow
    QApplication.instance() or QApplication([])
    gate(tmp_path, lambda: signed({'github': NEW})).check()
    slow = threading.Event()

    def fetch():
        slow.wait(10)
        raise OSError('mạng chậm')

    window = MainWindow(Settings(str(tmp_path / 'settings.json')), gate(tmp_path, fetch))
    try:
        assert window.pages.currentWidget() is window.lockPage
    finally:
        slow.set()
        window.close()


def test_quayLaiSau30Phut_kiemLai(openWindow, monkeypatch):
    from PySide6.QtCore import Qt

    from src.ui import main_window
    window = openWindow(offline)
    now, checks = [1000.0], []
    monkeypatch.setattr(main_window.time, 'monotonic', lambda: now[0])
    monkeypatch.setattr(window, 'checkUpdate', lambda: checks.append(1))
    away, back = Qt.ApplicationState.ApplicationInactive, Qt.ApplicationState.ApplicationActive
    window.inactiveSince = None
    for minutes, expected in ((29, 0), (30, 1)):
        window._onAppState(away)
        now[0] += minutes * 60
        window._onAppState(back)
        assert len(checks) == expected
