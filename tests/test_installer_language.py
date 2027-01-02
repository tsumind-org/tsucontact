# -*- coding: utf-8 -*-
"""Bộ cài chỉ có tiếng Việt (PRODUCT_POLICY.md mục 1, PACKAGING.md mục 3.2)."""
import re
from pathlib import Path

import pytest

INNO = Path(__file__).resolve().parent.parent / 'packaging' / 'inno'


def test_bo_cai_chi_khai_bao_tieng_viet():
    iss = (INNO / 'tsucontact.iss').read_text(encoding='utf-8')
    assert re.findall(r'^Name: .*MessagesFile: .*$', iss, re.M) == ['Name: "vi"; MessagesFile: "Vietnamese.isl"']


@pytest.mark.parametrize('key', ['ButtonNext', 'ButtonBack', 'ButtonInstall', 'ButtonCancel', 'ButtonFinish',
                                 'SetupAppTitle', 'UninstallAppTitle', 'CreateDesktopIcon', 'LaunchProgram'])
def test_nhan_bo_cai_la_tieng_viet(key):
    raw = (INNO / 'Vietnamese.isl').read_bytes()
    # Không có BOM thì ISCC có thể đọc theo bảng mã 1258 và làm hỏng dấu tiếng Việt.
    assert raw.startswith(b'\xef\xbb\xbf')
    value = re.search(rf'^{key}=(.+)$', raw.decode('utf-8-sig'), re.M)
    assert value and any(ord(c) > 127 for c in value.group(1))
