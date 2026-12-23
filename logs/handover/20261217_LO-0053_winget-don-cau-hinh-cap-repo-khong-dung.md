# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - winget don cau hinh cap repo khong dung

- **Mã phiếu**: LO-0053
- **Từ**: tsumind-standards (phiên kiểm kê CL4) - **Đến**: tsumind-org/tsucontact
- **Thời điểm**: 21:36 17/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Kiểm kê chỉ đọc Phase CL4 (ADR-0034). `WINGET_TOKEN` là secret cấp repo nhưng không tệp nào trong `.github` trên `origin/main` nhắc tới. Token ghi không dùng là bề mặt tấn công thừa.

## 2. Việc / đề xuất cụ thể

- [ ] Xác nhận không quy trình nào cần (kể cả nhánh đang làm), rồi xoá secret cấp repo. Còn cần thì chuyển vào Environment giới hạn `main`.
- [ ] Token không còn nơi dùng nào khác thì ghi việc 👤 thu hồi; `tsudisk` có thể đang dùng chung tài khoản cấp token, kiểm trước.

- [ ] KHÔNG xoá khi chưa hỏi chủ dự án: ở tsufiles secret cùng tên được đặt có chủ đích cho bước nộp winget tự động chưa viết (DP-0006).

## 3. Bằng chứng

`git grep WINGET_TOKEN origin/main -- .github` không có kết quả; secret còn trong `gh api repos/tsumind-org/tsucontact/actions/secrets`.

## 4. Bài học rút ra

- Kiểm từng ruleset và từng Environment, không chỉ kiểm "đã có": một ruleset đạt không bù được luật nằm ở ruleset khác có bypass.

## 6. Tiêu chí xong

- Đọc lại bằng đúng API ở mục 3 cho kết quả đã sửa; CI và lượt phát hành/deploy kế tiếp đạt.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
