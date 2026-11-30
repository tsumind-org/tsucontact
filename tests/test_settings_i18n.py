# -*- coding: utf-8 -*-
"""Tùy chọn người dùng và bản dịch."""
import json
import re

import pytest

from src import i18n
from src.i18n import en, vi
from src.services import settings as settingsModule
from src.services.settings import DEFAULTS, Settings


def test_mac_dinh_khi_chua_co_file(tmp_path):
    s = Settings(str(tmp_path / 'settings.json'))
    assert {k: s.get(k) for k in DEFAULTS} == DEFAULTS
    assert s.get('language') == 'system'
    assert s.get('theme') == 'system'


def test_ghi_nguyen_tu_va_doc_lai(tmp_path):
    path = tmp_path / 'sub' / 'settings.json'
    Settings(str(path)).set('pagesize.preview', 50)
    assert Settings(str(path)).get('pagesize.preview') == 50
    assert [p.name for p in path.parent.iterdir()] == ['settings.json']


@pytest.mark.parametrize('stored', [
    '{"pagesize.preview": 999, "theme": "hong", "language": "fr", "fixLeadingZero": "yes"}',
    '{"pagesize.preview": true, "theme": 1, "language": null}', 'không phải json', '[1, 2]',
])
def test_gia_tri_hong_hoac_la_quay_ve_mac_dinh(tmp_path, stored):
    path = tmp_path / 'settings.json'
    path.write_text(stored, encoding='utf-8')
    s = Settings(str(path))
    assert {k: s.get(k) for k in DEFAULTS} == DEFAULTS


def test_tu_choi_khoa_va_gia_tri_la(tmp_path):
    s = Settings(str(tmp_path / 'settings.json'))
    with pytest.raises(KeyError):
        s.set('lastFile', 'C:/danh-ba.csv')
    with pytest.raises(ValueError):
        s.set('pagesize.preview', 25)


def test_file_qua_lon_bi_bo_qua(tmp_path):
    path = tmp_path / 'settings.json'
    path.write_text(json.dumps({'theme': 'light', 'pad': 'x' * 70_000}), encoding='utf-8')
    assert Settings(str(path)).get('theme') == 'system'


def test_mac_dinh_he_thong_va_am_cu_thanh_sang(tmp_path):
    # Chỉ Sáng / Tối / Hệ thống; máy mới mặc định Hệ thống (PRODUCT_POLICY mục 1); 'warm' cũ đọc thành Sáng
    from src.services.settings import THEMES
    assert THEMES == ('light', 'dark', 'system')
    assert Settings(str(tmp_path / 'chua-co.json')).get('theme') == 'system'
    path = tmp_path / 'settings.json'
    path.write_text(json.dumps({'theme': 'warm'}), encoding='utf-8')
    assert Settings(str(path)).get('theme') == 'light'


def test_may_da_cai_khong_doi_dot_ngot(tmp_path):
    # PRODUCT_POLICY mục 1.2: settings.json của bản cũ thiếu khoá theme/language => giữ mặc định ngầm cũ (Tối + vi)
    path = tmp_path / 'settings.json'
    path.write_text(json.dumps({'pagesize.preview': 50}), encoding='utf-8')
    s = Settings(str(path))
    assert (s.get('theme'), s.get('language'), s.get('pagesize.preview')) == ('dark', 'vi', 50)
    path.write_text(json.dumps({'theme': 'light', 'language': 'en'}), encoding='utf-8')
    s = Settings(str(path))
    assert (s.get('theme'), s.get('language')) == ('light', 'en')   # lựa chọn đã lưu luôn thắng


@pytest.mark.parametrize(('system', 'expected'), [
    (['vi-VN', 'en-US'], 'vi'), (['vi'], 'vi'), (['en-US', 'vi-VN'], 'en'), (['ja-JP'], 'en'), ([], 'en'),
])
def test_ngon_ngu_theo_he_thong_muc_1_4(system, expected):
    # PRODUCT_POLICY mục 1.4: hệ thống vi / en / ja => vi / en / en; lựa chọn đã lưu thắng hệ thống
    from src.services.settings import resolveLanguage
    assert resolveLanguage('system', system) == expected
    assert resolveLanguage('vi', ['ja-JP']) == 'vi'
    assert resolveLanguage('en', ['vi-VN']) == 'en'


def test_bang_mau_den_tim_dat_tuong_phan():
    # Lớp bản sắc products/contact.json (tsumind-standards v5.0.0) phải được áp lên lớp nền chung, và các cặp
    # chữ/nền đạt WCAG AA ở cả hai chế độ
    import json

    from src.services.tokens import PRODUCT_FILE, THEMES, loadTokens

    with open(PRODUCT_FILE, encoding='utf-8') as f:
        product = json.load(f)

    def lum(hexColor):
        rgb = [int(hexColor[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
        return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]

    def ratio(a, b):
        hi, lo = sorted((lum(a), lum(b)), reverse=True)
        return (hi + 0.05) / (lo + 0.05)

    assert THEMES == ('light', 'dark')
    assert loadTokens('dark').color('bg-base') == '#0A0A0A'
    assert loadTokens('dark').color('primary') == product['colors']['dark']['primary'] == '#F182BA'
    assert loadTokens('light').color('primary') == product['colors']['light']['primary'] == '#AB437B'
    # Bộ bo góc `tron`: nút viên thuốc, nhưng Qt chỉ nhận bán kính <= nửa chiều cao
    t = loadTokens('dark')
    assert (t.radius('sm'), t.radius('md'), t.radius('lg'), t.radius('control')) == (8, 14, 20, 999)
    assert t.pill(36) == 18
    assert t.displayFamilies()[0] == 'Nunito'
    for theme in THEMES:
        t = loadTokens(theme)
        for bg in ('bg-base', 'bg-surface', 'bg-subtle', 'bg-hover'):
            for fg in ('text-primary', 'text-secondary', 'text-muted', 'text-link'):
                assert ratio(t.color(fg), t.color(bg)) >= 4.5, (theme, fg, bg)
        for fg in ('border-control', 'focus-ring'):
            assert ratio(t.color(fg), t.color('bg-base')) >= 3, (theme, fg)
        assert ratio(t.color('on-primary'), t.color('primary')) >= 4.5, theme
        for status in ('success', 'warning', 'danger', 'info'):
            assert ratio(t.color('on-status'), t.color(status)) >= 4.5, (theme, status)


def test_xoa_csdl_tam_cua_ban_cu(tmp_path, monkeypatch):
    monkeypatch.setattr(settingsModule.tempfile, 'gettempdir', lambda: str(tmp_path))
    legacy = tmp_path / settingsModule.LEGACY_DIRNAME
    legacy.mkdir()
    (legacy / 'contacts_data.db').write_bytes(b'PII')
    (legacy / 'khac.txt').write_text('giữ lại', encoding='utf-8')
    removed = settingsModule.removeLegacyData()
    assert len(removed) == 1
    assert not (legacy / 'contacts_data.db').exists()
    assert (legacy / 'khac.txt').exists()


def test_hai_ban_dich_cung_bo_khoa_va_cung_tham_so():
    assert set(vi.STRINGS) == set(en.STRINGS)
    for key in vi.STRINGS:
        params = lambda s: set(re.findall(r'{(\w+)}', s))  # noqa: E731
        assert params(vi.STRINGS[key]) == params(en.STRINGS[key]), key


def test_moi_ma_loi_deu_co_ban_dich():
    import ast
    import pathlib
    root = pathlib.Path(__file__).resolve().parent.parent / 'src' / 'core'
    codes = set()
    for path in root.glob('*.py'):
        for node in ast.walk(ast.parse(path.read_text(encoding='utf-8'))):
            kind = getattr(getattr(node, 'func', None), 'id', '')
            if (isinstance(node, ast.Call) and kind in ('Issue', 'CsvError', 'MappingError')
                    and node.args and isinstance(node.args[0], ast.Constant)):
                prefix = {'Issue': 'issue', 'CsvError': 'csv', 'MappingError': 'mapping'}[kind]
                codes.add(f'{prefix}.{node.args[0].value}')
    from src.engine.validate import buildRecord  # noqa: F401 - mã lỗi phone_* trả về qua biến
    phoneCodes = ('phone_no_digits', 'phone_invalid_chars', 'phone_bad_length', 'phone_leading_zero_added')
    codes |= {f'issue.{c}' for c in phoneCodes}
    missing = sorted(c for c in codes if c not in vi.STRINGS)
    assert not missing


def test_dinh_dang_so_theo_ngon_ngu():
    i18n.setLanguage('vi')
    assert i18n.formatNumber(1128) == '1.128'
    i18n.setLanguage('en')
    assert i18n.formatNumber(1128) == '1,128'
    i18n.setLanguage('vi')


def test_di_tru_thu_muc_cau_hinh_ten_cu(tmp_path):
    old = tmp_path / settingsModule.LEGACY_DIRNAME
    old.mkdir()
    (old / 'settings.json').write_text('{"theme": "light"}', encoding='utf-8')
    assert settingsModule.migrateLegacyConfig(str(tmp_path)) is True
    new = tmp_path / 'tsucontact'
    assert (new / 'settings.json').exists() and not old.exists()
    assert settingsModule.Settings(str(new / 'settings.json')).get('theme') == 'light'
    # Chạy lại: không làm gì, không ghi đè thư mục mới
    assert settingsModule.migrateLegacyConfig(str(tmp_path)) is False


def test_di_tru_khong_ghi_de_thu_muc_moi(tmp_path):
    (tmp_path / settingsModule.LEGACY_DIRNAME).mkdir()
    (tmp_path / 'tsucontact').mkdir()
    assert settingsModule.migrateLegacyConfig(str(tmp_path)) is False
    assert (tmp_path / settingsModule.LEGACY_DIRNAME).exists()
