# Quyền riêng tư của TsuContact

Cập nhật: 25/12/2026. Áp dụng cho các bản phát hành sau 26.11.2201. Bản 26.11.2201 trở về trước không có kết nối mạng nào.

## Tóm tắt

- Danh bạ của bạn được xử lý ngay trên máy và không được gửi đi đâu.
- Không có tài khoản, không đo lường, không quảng cáo.
- Ứng dụng có đúng một kết nối mạng: hỏi `tsumind.com` xem có bản mới không.

## Ứng dụng đọc gì

Ứng dụng chỉ đọc tệp CSV do bạn chọn. Tệp này có thể chứa họ tên, số điện thoại, email, ngày sinh, địa chỉ và nơi làm việc của nhiều
người. Dữ liệu nằm trong bộ nhớ khi ứng dụng đang mở và mất khi bạn đóng ứng dụng.

## Ứng dụng ghi gì xuống máy

| Tệp | Nội dung | Ở đâu |
| --- | --- | --- |
| Tệp vCard, báo cáo lỗi | Liên hệ bạn xuất ra | Nơi bạn chọn khi bấm xuất |
| `settings.json` | Giao diện, ngôn ngữ, số dòng mỗi trang, hai tùy chọn xử lý số | `%LOCALAPPDATA%\tsucontact` |
| `versions.json` | Danh sách phiên bản tải từ `tsumind.com`, không có dữ liệu của bạn | `%LOCALAPPDATA%\tsucontact` |

Gỡ cài đặt không xóa các tệp này. Muốn xóa sạch, hãy xóa thư mục `%LOCALAPPDATA%\tsucontact` và các tệp bạn đã xuất.

## Kết nối mạng

Ứng dụng tải danh sách phiên bản có chữ ký từ `tsumind.com` lúc mở, mỗi 6 giờ và khi bạn quay lại sau 30 phút. Yêu cầu này để lộ địa chỉ IP, như mọi yêu cầu web, và tên ứng dụng. Nó không
kèm danh bạ, tên máy, tên người dùng hay mã định danh nào. Không có mạng thì ứng dụng vẫn chạy bình thường.

Khi bạn bấm một liên kết, ứng dụng hiện địa chỉ đầy đủ và chỉ mở trình duyệt sau khi bạn đồng ý.

## Danh bạ của người khác

Tệp danh bạ thường chứa dữ liệu cá nhân của người khác. Bạn quyết định dùng và chia sẻ các tệp đó, nên hãy bảo đảm mình được phép làm vậy.

## Website contact.tsumind.com

Website này không có tài khoản, không đặt cookie theo dõi và không dùng công cụ đo lường. Máy chủ nhận những gì mọi trình duyệt đều gửi
khi mở một trang, gồm địa chỉ IP và loại trình duyệt. Cách xử lý dữ liệu đó, bên kiểm soát dữ liệu và các quyền của bạn nằm ở
[chính sách chung của TsuMIND](https://tsumind.com/privacy).

## Liên hệ

Câu hỏi hoặc yêu cầu về dữ liệu cá nhân: privacy@tsumind.com.
