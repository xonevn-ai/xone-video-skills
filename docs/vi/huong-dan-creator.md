# Làm video bằng AI cho YouTuber và nhà sáng tạo

AI giỏi nhất ở phần việc lặp lại: tìm góc kể, viết nháp, cắt, phụ đề, đổi khung. Ý tưởng, trải nghiệm thật và quyết định cuối vẫn là của bạn. Đó cũng là thứ giúp kênh không bị xem là nội dung hàng loạt.

## Quy trình bảy bước

1. **Chốt một lời hứa.** Một câu: xem xong, người xem biết hoặc làm được gì.
2. **Viết năm câu mở đầu, chọn một.** Câu tốt có một chi tiết cụ thể, nói với "bạn", và chưa trả lời ngay.
3. **Viết kịch bản kèm hình.** Mỗi ý ghi rõ trên màn hình có gì. Đọc to và bấm giờ.
4. **Quay hoặc tạo hình.** Cảnh thật cho phần cần tin. Hình AI cho phần không quay được.
5. **Dựng.** Cắt khoảng lặng, thêm phụ đề, cân âm lượng, xuất bản ngang và dọc.
6. **Đóng gói.** Tiêu đề và thumbnail nói hai phần khác nhau của cùng một lời hứa.
7. **Kiểm rồi đăng.** Xem hết trên điện thoại, có tiếng và tắt tiếng.

Sau 48 giờ, xem biểu đồ giữ chân: chỗ tụt mạnh nhất là bài học cho video sau.

## Câu lệnh mẫu

Thay phần trong ngoặc nhọn. Câu lệnh dùng được cả khi chưa cài skill.

**1. Tìm góc kể**

```text
Kênh của tôi: ‹chủ đề, người xem›. Ý tưởng: ‹một câu›.
Đề xuất 5 góc kể khác hẳn nhau. Mỗi góc ghi: lời hứa với người xem, thứ tôi phải có để chứng minh, lý do người xem bỏ đi giữa chừng.
Không bịa số liệu. Chỗ nào cần kiểm chứng thì đánh dấu.
```

**2. Câu mở đầu**

```text
Viết 5 câu mở đầu dưới 10 giây cho góc số ‹n›, tiếng Việt nói tự nhiên.
Mỗi câu có một chi tiết cụ thể từ trải nghiệm này: ‹kể 3-5 câu chuyện thật của bạn›.
Không dùng "bí mật", "sốc", "xin chào các bạn". Tự chỉ ra câu yếu nhất và vì sao.
```

**3. Kịch bản**

```text
Viết kịch bản ‹số phút› từ câu mở đầu số ‹n›.
Bảng ba cột: lời nói, trên màn hình, nguồn cần kiểm.
Một ý mỗi đoạn. Giữ giọng của tôi như đoạn mẫu này: ‹dán 200 chữ bạn từng nói›.
```

**4. Dựng video có sẵn**

```text
Dùng ffmpeg-skill với tệp ‹tên.mp4›. Trước tiên đưa kế hoạch, chờ tôi đồng ý mới xuất.
Cắt khoảng lặng dài, phụ đề tiếng Việt (language vi), âm lượng -14 LUFS.
Cho tôi sửa tệp SRT trước khi gắn chữ vào hình. Giữ nguyên tệp gốc.
```

**5. Tách Shorts**

```text
Đây là lời đã sửa kèm thời gian: ‹tệp SRT›.
Chọn 5 đoạn 20-45 giây tự đứng được, không cần xem video dài. Mỗi đoạn ghi thời gian, câu mở mới, lý do chọn.
```

**6. Tiêu đề và thumbnail**

```text
Viết 8 cặp tiêu đề và thumbnail. Chữ trên thumbnail tối đa 4 từ và không lặp tiêu đề.
Loại mọi cặp hứa điều video không có. Chọn 2 cặp tốt nhất và nói rõ khác nhau ở đâu để tôi thử A/B.
```

**7. Soát trước khi đăng**

```text
Đóng vai một người xem khó tính. Đọc kịch bản, liệt kê: câu nào có thể sai sự thật, đoạn nào dài dòng, lời hứa nào chưa trả.
Xếp theo mức nghiêm trọng, kèm cách sửa.
```

## Viết bài hướng dẫn dùng AI

Bài hướng dẫn tốt cho người đọc làm theo được ngay lần đầu.

1. Mở bằng kết quả: "Sau 15 phút, bạn có một Shorts phụ đề tiếng Việt".
2. Ghi trước những thứ cần có: tài khoản, chi phí, thiết bị, thời gian.
3. Mỗi bước một hành động, kèm câu lệnh sao chép được và ảnh kết quả đúng.
4. Nêu hai, ba lỗi hay gặp và cách sửa.
5. Nói thẳng chỗ AI làm sai mà bạn phải sửa tay. Phần này đáng tin nhất.
6. Tự làm lại từ đầu bằng chính bài viết trước khi đăng.

## Quy định YouTube cần nhớ

| Trường hợp | Khai báo AI? |
|---|---|
| Cảnh AI trông như thật | Có |
| Nhạc AI là nội dung chính của video | Có |
| Nhân bản giọng để người thật "nói" điều họ không nói | Có, và cần được phép |
| Giọng nhân bản của chính bạn để lồng tiếng | Không |
| AI viết kịch bản, tiêu đề, thumbnail, phụ đề | Không |
| Hoạt hình rõ ràng không thật | Không |

Theo YouTube, riêng việc khai báo không làm giảm người xem hay khả năng kiếm tiền; cố tình không khai báo nhiều lần thì có thể bị phạt ([nguồn](https://support.google.com/youtube/answer/14328491?hl=en)).

YouTube không cấm dùng AI để kiếm tiền. Họ từ chối nội dung làm hàng loạt từ một khuôn, clip AI ghép không có mạch kể, và nhân vật AI đóng vai chuyên gia về sức khoẻ, pháp luật, tài chính, chính trị ([nguồn](https://support.google.com/youtube/answer/1311392?hl=en)). Quy định hay đổi, hãy mở lại trang gốc trước khi đăng.

## Sáu lỗi hay gặp

- Tin phụ đề tự động. Tên riêng, thương hiệu và từ tiếng Anh rất hay sai.
- Dùng phông thiếu dấu. Thử trước dòng "Tiếng Việt: ẫ ữ ỗ ợ ặ".
- Để AI bịa số liệu hoặc lời khách hàng.
- Dùng một khuôn cho mọi video.
- Đăng bản đầu tiên AI đưa.
- Nhạc, ảnh, giọng không rõ quyền sử dụng.
