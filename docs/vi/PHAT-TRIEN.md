# Hướng dẫn phát triển - Tsu Contact

> Theo mẫu bộ quy ước `.standards/docs/templates/PHAT-TRIEN.md` (`TESTING_QUALITY.md` mục 9, ADR-0009 mục 2.2.1, phiếu KN5R).

## 1. Target phát hành

- Windows **`x64`** (một target). Máy Windows 11 ARM chạy bản x64 qua lớp giả lập Prism.
- Ngoại lệ ARM64: **không có**.

## 2. Vòng lặp nhanh

| Phần | Lệnh |
| --- | --- |
| Python + Qt | `pip install --require-hashes --no-deps -r requirements.txt -r requirements-dev.txt` rồi `python tsucontact.pyw` |

Test: `python -m pytest -q tests` (Linux, WSL: giao diện chạy offscreen); trên Windows `powershell -File scripts\test-gui-win.ps1`. Cổng quy ước: `./scripts/check-standards.sh`.

## 3. Chạy tay kiến trúc phụ

Không có job ARM64. Không có workflow của nền tảng đã dừng.

## 4. Độ chính xác

Chạy trước khi gộp mọi thay đổi về dựng, đóng gói hay thư viện; kết quả đổi thì không gộp (`TESTING_QUALITY.md` mục 10).

| Đối tượng | Lệnh |
| --- | --- |
| Đọc CSV | `python -m pytest -q tests/test_core_input.py` với tệp trong `tests/fixtures/` |
| Xuất vCard | `python -m pytest -q tests/test_core_vcard.py`, đọc lại bằng bộ đọc độc lập `tests/vcard_reader.py` |
