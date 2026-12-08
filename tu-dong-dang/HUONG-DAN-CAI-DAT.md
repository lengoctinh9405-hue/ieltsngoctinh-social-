# Tự động đăng Fanpage miễn phí (Facebook Graph API + GitHub Actions)

Sau khi cài một lần (khoảng 15–20 phút), mỗi ngày hệ thống tự:
- 07:07 hẹn giờ **bài ảnh 11:30** (4 ảnh + caption) và **Reel 19:00** (video + caption) của hôm nay;
- 11:47 và 19:17 tự thêm **bình luận đầu tiên** (đáp án).

Anh không phải tải ảnh hay video nữa. Bài đã hẹn hiện trong Meta Business Suite → Planner (Lịch), anh vẫn sửa hoặc xoá được trước giờ đăng.

## Bước 1 – Tạo ứng dụng Meta (một lần)
1. Vào https://developers.facebook.com → đăng nhập bằng tài khoản Facebook đang quản trị Fanpage → **My Apps → Create App**.
2. Chọn mục đích **Other / Khác** → loại **Business** → đặt tên, ví dụ "Dang bai IELTS Ngoc Tinh" → Create.
3. Ứng dụng để nguyên chế độ **Development** cũng được: anh là quản trị viên ứng dụng nên dùng được cho Fanpage của chính mình.

## Bước 2 – Lấy mã truy cập Fanpage (Page token) không hết hạn
1. Mở https://developers.facebook.com/tools/explorer
2. Ô **Meta App**: chọn app vừa tạo. Ô **User or Page**: chọn **Get User Access Token**.
3. Tick 3 quyền: `pages_show_list`, `pages_read_engagement`, `pages_manage_posts` → **Generate Access Token** → cho phép Fanpage IELTS Ngọc Tỉnh.
4. Bấm biểu tượng **i** cạnh mã → **Open in Access Token Tool** → bấm **Extend Access Token** (gia hạn) → chép mã dài mới.
5. Quay lại Graph API Explorer, dán mã dài đó vào ô Access Token, gõ truy vấn `me/accounts` → **Submit**.
6. Trong kết quả, tìm Fanpage IELTS Ngọc Tỉnh: chép `id` (mã Fanpage) và `access_token` (mã Fanpage – loại này không hết hạn).

## Bước 3 – Dán 2 mã vào GitHub (một lần)
1. Mở https://github.com/lengoctinh9405-hue/ieltsngoctinh-social-/settings/secrets/actions
2. **New repository secret**: tên `FB_PAGE_ID`, giá trị = mã Fanpage.
3. **New repository secret**: tên `FB_PAGE_TOKEN`, giá trị = access_token của Fanpage.
4. (Tuỳ chọn) Tab **Variables** → `BAT_DAU` = ngày bắt đầu tự đăng, ví dụ `2026-12-14`. Nếu muốn tự đăng Reel bằng tay thì thêm `CHI_ANH` = `1`.

## Bước 4 – Bật và chạy thử
1. Mở tab **Actions** của kho → nếu GitHub hỏi thì bấm **I understand… enable**.
2. Chọn **Tu dong dang Fanpage** → **Run workflow** → để `kiem-tra` → Run. Sau khoảng 1 phút phải thấy dấu ✓ xanh và dòng "Token hợp lệ cho Fanpage: …".
3. Từ đó mỗi ngày hệ thống tự chạy. Nếu có lỗi, GitHub gửi email cho anh.

**Lưu ý**
- Không chia sẻ mã Page token cho ai. Nếu lỡ lộ: vào Meta for Developers đổi mã, rồi cập nhật lại secret.
- Ngày nào anh đã tự đăng tay rồi thì đặt `BAT_DAU` sau ngày đó để không bị đăng trùng.
- Muốn tạm dừng: tab Actions → Tu dong dang Fanpage → **… → Disable workflow**.
