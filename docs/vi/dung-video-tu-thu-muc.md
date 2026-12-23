# Từ thư mục video quay sẵn đến video hoàn chỉnh

Bạn quay, bỏ hết vào một thư mục, nói bạn muốn video gì. AI xem từng cảnh, chép lời, đề xuất cách ghép. Bạn chọn, rồi nhận MP4 hoặc gói để làm tiếp trong CapCut. Tệp gốc không bị đụng tới.

## Chuẩn bị một lần

1. Máy tính có [Claude Code](https://claude.com/claude-code) hoặc trợ lý khác đọc được skill và chạy được lệnh.
2. FFmpeg. Mac: `brew install ffmpeg`. Windows: `winget install ffmpeg`. Ubuntu: `sudo apt install ffmpeg`.
3. Bộ chép lời, chỉ cần khi video có người nói: `pip install faster-whisper`. Lần đầu nó tải mô hình khoảng 1,6 GB, sau đó chạy trên máy bạn, không gửi video đi đâu. Hình trích từ video thì trợ lý AI bạn dùng sẽ xem.
4. Cài skill theo [README](../../README.md).

## Làm một video

**1. Gom tệp.** Một thư mục cho một video: cảnh quay, ảnh, một bài nhạc bạn có quyền dùng. Có lời đọc riêng thì đặt tên `loi-doc.mp3` ([chọn giọng đọc](giong-doc.md)).

**2. Nhắn cho AI:**

```text
Dựng video từ thư mục ‹đường dẫn›.
Mục đích: ‹giới thiệu quán cà phê mới›. Người xem: ‹khách quanh khu vực›.
Đăng ở ‹Reels, khung dọc›, dài khoảng ‹30 giây›.
Xem hết cảnh trước, rồi đề xuất 2 cách ghép cho tôi chọn.
```

**3. Chọn cách ghép.** AI cho biết cảnh nào dùng, cảnh nào bỏ và vì sao. Chưa ưng thì nói thẳng: "mở bằng cảnh rót cà phê", "bỏ đoạn tôi nói vấp", "nhanh hơn ở giữa".

**4. Xem bản nháp.** Kiểm phụ đề trước tiên: tên riêng và từ tiếng Anh hay sai nhất.

**5. Chọn cách hoàn thiện.**

| Muốn | Nhắn | Nhận được |
|---|---|---|
| Đăng luôn | "Xuất bản cuối" | `dung/thanh-pham.mp4` |
| Thêm hiệu ứng, chữ động, nhãn dán | "Chuyển sang CapCut" | `dung/capcut`: clip đã cắt, phụ đề, nhạc, các bước làm |

**6. Nhờ soát lần cuối:** "Dùng agent soat-video soát bản này". Sau đó tự xem hết một lượt có bật tiếng, vì AI không nghe được.

## Quay sao cho AI dễ dựng

- Mỗi cảnh giữ máy ít nhất 5 giây, một hành động.
- Quay cùng một chiều, ngang hoặc dọc, theo nơi sẽ đăng.
- Nói vấp thì dừng một giây rồi nói lại cả câu.
- Quay thêm 5 đến 10 cảnh phụ: tay, đồ vật, không gian. Đây là thứ che vết cắt.
- Micro gần miệng quan trọng hơn máy quay đẹp.

## Khi gặp lỗi

| Hiện tượng | Cách xử lý |
|---|---|
| "FFmpeg này không gắn chữ được" | Bản FFmpeg rút gọn. Cài bản đầy đủ, hoặc xuất không chữ rồi nhập `phu-de.srt` vào CapCut |
| "Kế hoạch đã đổi sau khi tạo phụ đề" | Tạo lại phụ đề, chép lại các chỗ bạn đã sửa tay |
| Chữ mất dấu | Đổi phông: "dùng phông Be Vietnam Pro" |
| Cảnh ngang bị cắt mất người khi lên khung dọc | "Dời khung sang trái" hoặc "dùng nền mờ cho cảnh 3" |
| Máy yếu, chép lời chậm | Dùng mô hình `small` và sửa phụ đề kỹ hơn |

## Giới hạn

Skill này cắt, ghép, chỉnh khung, tốc độ, âm lượng và phụ đề. Nó không làm chuyển cảnh, chữ động, chống rung hay đồng bộ nhiều máy quay. Phần thử nghiệm dùng cảnh ngắn; với thư mục hàng giờ cảnh quay, hãy chia theo ngày hoặc địa điểm.
