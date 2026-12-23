# Chính sách bảo mật - TsuContact

## Báo lỗ hổng

**KHÔNG mở issue công khai.** Viết thư tới [security@tsumind.com](mailto:security@tsumind.com) hoặc dùng [Báo cáo lỗ hổng riêng tư của GitHub](https://github.com/tsumind-org/tsucontact/security/advisories/new).
Vui lòng gửi: phiên bản, cách tái hiện (tệp CSV mẫu **không chứa dữ liệu thật**), tác động.

Cam kết phản hồi trong 7 ngày, bản sửa cho lỗi nghiêm trọng trong 30 ngày. Quy trình chung của hệ
sinh thái: [`.standards/SECURITY.md`](.standards/SECURITY.md).

## Phạm vi

Ứng dụng chạy ngoại tuyến, không tài khoản, không kết nối mạng. Mô hình mối đe dọa và biện pháp
đang áp dụng: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) mục 5.

## Kiểm chứng bản tải về

Mỗi bản phát hành kèm `SHA256SUMS.txt`, SBOM `*.cdx.json` và chứng thực nguồn gốc bản build:

```bash
gh attestation verify tsucontact_<phiên-bản>_windows-x64-setup.exe --repo tsumind-org/tsucontact
# Bản đến 26.11.2201 (dựng trước khi đổi tên org): --repo tsudev-org/tsucontact  # TMNC-EXCEPTION: chứng thực bản cũ ghi tên org cũ
```
