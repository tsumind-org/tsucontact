# -*- coding: utf-8 -*-
"""Cổng bắt buộc cập nhật (.standards/docs/APP_INTEGRITY.md mục 2): đọc bản kê phiên bản có chữ ký của tsumind.com.

Đây là đường mạng DUY NHẤT của app (network-egress.json): hai lệnh GET cố định, không gửi gì về danh bạ hay người
dùng.
Không tải được, sai chữ ký hay hết hạn thì bỏ qua, app dùng bình thường.
"""
from __future__ import annotations

import base64
import binascii
import json
import os
import re
import sys
import time
import urllib.request
from collections.abc import Callable
from dataclasses import dataclass

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from src.app_info import APP_OS, APP_SLUG, APP_VERSION

# Đường dẫn là hợp đồng vĩnh viễn (XD-0062), không đổi theo tên hệ.
MANIFEST_URL = 'https://tsumind.com/.well-known/tsudev/versions.json'  # TMNC-EXCEPTION: XD-0062
# Khoá công khai ký bản kê, ghim lúc dựng (`kid` -> Ed25519 dạng base64url).
KEYS = {'tsu-versions-2026b': '6WL-wocmhJK_ULIwy9UUcedAKT5jJZ3tEIliytVk4q0'}

MAX_BYTES = 256 * 1024
MAX_SIGNATURE_BYTES = 1024
MAX_LIFETIME_S = 7 * 24 * 3600
CLOCK_SKEW_S = 3600
MAX_RECENT = 10
TIMEOUT_S = 5

_VERSION = re.compile(r'(\d{2})\.([1-9]|1[0-2])\.(\d{4})(?:-(beta|rc)\.([1-9]\d{0,3}))?', re.ASCII)


class ManifestError(ValueError):
    """Bản kê hỏng, sai chữ ký hoặc hết hạn: bỏ qua bản kê đó, không khoá vì nó."""


def parseVersion(text: object) -> tuple[int, int, int, int, int] | None:
    """`YY.M.DDNN[-beta.N|-rc.N]` thành bộ số so sánh được; `None` khi sai khuôn."""
    m = _VERSION.fullmatch(text) if isinstance(text, str) else None
    if m is None:
        return None
    stage = {'beta': 0, 'rc': 1, None: 2}[m[4]]
    return int(m[1]), int(m[2]), int(m[3]), stage, int(m[5] or 0)


@dataclass(frozen=True)
class Manifest:
    issuedAt: int
    expiresAt: int
    products: dict

    def newerThan(self, current: str, product: str, channel: str, platform: str) -> str | None:
        """Bản mới hơn `current` trên đúng kênh, hoặc `None`. Có `platforms.<nền tảng>` thì chỉ xét mục đó."""
        now = parseVersion(current)
        entry = _dict(_dict(_dict(self.products.get(product)).get('channels')).get(channel))
        own = _dict(_dict(entry.get('platforms')).get(platform))
        candidates = [(own or entry).get('latest')]
        if now and now[3] < 2 and own.get('paused') is not True:
            candidates.append(own.get('latest_pre') or entry.get('latest_pre'))
        newer = [(v, text) for text in candidates if now and (v := parseVersion(text)) and v > now]
        return max(newer)[1] if newer else None

    def behind(self, current: str, product: str, channel: str, platform: str) -> int:
        """Số bản phát hành mới hơn `current`. `recent` thiếu hoặc sai khuôn thì chỉ biết là 1, không đoán (2.6)."""
        now = parseVersion(current)
        if now is None or self.newerThan(current, product, channel, platform) is None:
            return 0
        entry = _dict(_dict(_dict(self.products.get(product)).get('channels')).get(channel))
        source = _dict(_dict(entry.get('platforms')).get(platform)) or entry
        recent = source.get('recent')
        if not isinstance(recent, list) or not 0 < len(recent) <= MAX_RECENT or recent[0] != source.get('latest'):
            return 1
        parsed = [parseVersion(text) for text in recent]
        if None in parsed or any(a <= b for a, b in zip(parsed, parsed[1:], strict=False)):
            return 1
        return max(1, sum(v > now for v in parsed))


def _dict(value: object) -> dict:
    return value if isinstance(value, dict) else {}


def _b64(text: str) -> bytes:
    try:
        return base64.b64decode(text + '=' * (-len(text) % 4), altchars=b'-_', validate=True)
    except (binascii.Error, ValueError) as exc:
        raise ManifestError('base64url hỏng') from exc


def _object(raw: bytes) -> dict:
    try:
        value = json.loads(raw.decode('utf-8'))
    except (ValueError, RecursionError) as exc:
        raise ManifestError('JSON hỏng') from exc
    if not isinstance(value, dict):
        raise ManifestError('không phải object')
    return value


def verifyManifest(payload: bytes, signature: str, now: float, keys: dict[str, str] | None = None) -> Manifest:
    """Kiểm chữ ký TRƯỚC khi đọc nội dung (JWS tách nội dung, EdDSA)."""
    if len(payload) > MAX_BYTES:
        raise ManifestError('bản kê quá lớn')
    parts = signature.strip().split('.')
    if len(signature) > MAX_SIGNATURE_BYTES or len(parts) != 3 or parts[1]:
        raise ManifestError('chữ ký sai khuôn')
    header = _object(_b64(parts[0]))
    kid = header.get('kid')
    key = (KEYS if keys is None else keys).get(kid) if isinstance(kid, str) else None
    if set(header) != {'alg', 'kid'} or header['alg'] != 'EdDSA' or key is None:
        raise ManifestError('khoá hoặc thuật toán lạ')
    body = base64.urlsafe_b64encode(payload).rstrip(b'=')
    try:
        Ed25519PublicKey.from_public_bytes(_b64(key)).verify(_b64(parts[2]), parts[0].encode('ascii') + b'.' + body)
    except InvalidSignature as exc:
        raise ManifestError('chữ ký sai') from exc
    data = _object(payload)
    issued, expires = data.get('issued_at'), data.get('expires_at')
    if type(data.get('v')) is not int or data['v'] != 1 or type(issued) is not int or type(expires) is not int:
        raise ManifestError('định dạng không hỗ trợ')
    if not (0 < expires - issued <= MAX_LIFETIME_S and issued <= now + CLOCK_SKEW_S and now < expires):
        raise ManifestError('bản kê hết hạn hoặc sai thời gian')
    if not isinstance(data.get('products'), dict):
        raise ManifestError('thiếu danh sách sản phẩm')
    return Manifest(issued, expires, data['products'])


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def fetchManifest() -> tuple[bytes, str]:
    """Tải bản kê và chữ ký: chỉ HTTPS tới địa chỉ cố định, không theo chuyển hướng, có trần kích thước."""
    opener = urllib.request.build_opener(_NoRedirect)

    def get(url: str, limit: int) -> bytes:
        request = urllib.request.Request(url, headers={'User-Agent': APP_SLUG})  # noqa: S310 - địa chỉ https cố định
        with opener.open(request, timeout=TIMEOUT_S) as response:
            data = response.read(limit + 1)
            if response.status != 200 or len(data) > limit:
                raise ManifestError('phản hồi không dùng được')
            return data

    return get(MANIFEST_URL, MAX_BYTES), get(MANIFEST_URL + '.sig', MAX_SIGNATURE_BYTES).decode('ascii')


def installChannel(executable: str | None = None) -> str:
    """Kênh đã cài, đoán theo thư mục chứa app: Scoop và winget có chỗ đặt riêng, còn lại là tải trực tiếp."""
    path = (executable or sys.executable).replace('\\', '/').lower()
    if '/scoop/apps/' in path:
        return 'scoop'
    if '/winget/packages/' in path:
        return 'winget'
    return 'github'


class UpdateGate:
    """Quyết định khoá. `check()` chạy ở thread nền, không ném lỗi; `required` là bản phải cập nhật lên hoặc `None`.

    Không có bản kê nào dùng được thì giữ nguyên trạng thái đang có; máy chủ hạ `latest` thì lượt kiểm sau tự mở khoá.
    """

    def __init__(self, cachePath: str, version: str = APP_VERSION, channel: str | None = None,
                 fetch: Callable[[], tuple[bytes, str]] = fetchManifest, keys: dict[str, str] | None = None,
                 clock: Callable[[], float] = time.time):
        self.version = version
        self.channel = channel or installChannel()
        self._cachePath, self._fetch, self._keys, self._clock = cachePath, fetch, keys, clock
        self._last: Manifest | None = None
        self.required: str | None = None
        self.behind = 0

    @property
    def isActive(self) -> bool:
        return parseVersion(self.version) is not None

    def applyCache(self) -> str | None:
        """Áp bản kê đệm ngay lúc mở app: đã biết có bản mới thì khoá luôn, không chờ mạng."""
        cached = self._cached() if self.isActive else None
        if cached:
            self._apply(cached)
        return self.required

    def _apply(self, manifest: Manifest) -> None:
        self.required = manifest.newerThan(self.version, APP_SLUG, self.channel, APP_OS)
        self.behind = manifest.behind(self.version, APP_SLUG, self.channel, APP_OS)

    def check(self) -> str | None:
        if not self.isActive:
            return None
        cached = self._cached()
        fresh = None
        try:
            payload, signature = self._fetch()
            fresh = verifyManifest(payload, signature, self._clock(), self._keys)
        except Exception:  # noqa: BLE001, S110 - mất mạng hay bản kê hỏng đều không được chặn người dùng
            pass
        # Cũ hơn bản đệm là bản kê bị phát lại: bỏ, dùng bản đệm.
        if fresh and cached and fresh.issuedAt < cached.issuedAt:
            fresh = None
        if fresh:
            self._last = fresh
            self._store(payload, signature)
        manifest = fresh or cached
        if manifest:
            self._apply(manifest)
        return self.required

    def _cached(self) -> Manifest | None:
        """Bản kê mới nhất còn hạn trong hai chỗ đệm. Tệp nằm ở chỗ người dùng ghi được nên luôn kiểm lại chữ ký."""
        found = []
        if self._last and self._last.expiresAt > self._clock():
            found.append(self._last)
        try:
            with open(self._cachePath, 'rb') as f:
                saved = _object(f.read(2 * MAX_BYTES))
            found.append(verifyManifest(_b64(saved['p']), saved['s'], self._clock(), self._keys))
        except Exception:  # noqa: BLE001, S110 - chưa có hoặc đã hỏng thì coi như chưa đệm
            pass
        return max(found, key=lambda m: m.issuedAt, default=None)

    def _store(self, payload: bytes, signature: str) -> None:
        temp = self._cachePath + '.tmp'
        try:
            os.makedirs(os.path.dirname(self._cachePath), exist_ok=True)
            with open(temp, 'w', encoding='ascii') as f:
                json.dump({'p': base64.urlsafe_b64encode(payload).decode('ascii').rstrip('='), 's': signature}, f)
            os.replace(temp, self._cachePath)
        except OSError:
            pass
