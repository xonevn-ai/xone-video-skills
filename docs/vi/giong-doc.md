# Chọn giọng đọc AI: Vbee, ElevenLabs hay giọng của bạn

Kiểm tra giá và điều khoản ngày 23/12/2026. Giá đổi thường xuyên, hãy mở trang gốc trước khi mua.

**Mặc định nên dùng:** giọng thật của bạn cho kênh cá nhân, Vbee cho video thuần Việt cần giọng vùng miền, ElevenLabs cho video nhiều ngôn ngữ hoặc cần diễn cảm.

## Chọn theo mục đích

| Bạn làm | Nên thử trước | Vì sao |
|---|---|---|
| Kênh cá nhân, chia sẻ trải nghiệm | Giọng thật, dọn tạp âm | Người xem gắn với giọng của bạn |
| Tin tức, đào tạo, sách nói tiếng Việt | Vbee | Nhiều giọng Bắc, Trung, Nam; chỉnh cách đọc từng từ |
| Quảng cáo, kể chuyện cần cảm xúc | ElevenLabs, so với Vbee | Điều khiển biểu cảm tốt; phải nghe kỹ dấu và tên Việt |
| Lồng tiếng Việt sang Anh và ngược lại | ElevenLabs | Mạnh về nhiều ngôn ngữ |
| Hiệu ứng âm thanh | ElevenLabs, hoặc skill `earshot` | Tạo từ mô tả |
| Chép lời tiếng Việt miễn phí | `faster-whisper` | Chạy trên máy bạn, đã dùng trong `dung-tu-thu-muc` |

Cách chắc nhất: lấy 30 giây khó nhất trong kịch bản (tên riêng, số, từ tiếng Anh), tạo bằng cả hai, nghe trên điện thoại rồi chọn.

## Chi phí và quyền sử dụng

| | Vbee | ElevenLabs |
|---|---|---|
| Miễn phí | 3.000 điểm mỗi ngày, khoảng 3.000 ký tự giọng cơ bản; tệp có thể kèm đoạn giới thiệu | 10.000 credit mỗi tháng, khoảng 10 phút |
| Dùng thương mại | Từ gói trả phí | Từ gói Starter, 6 USD/tháng. Gói miễn phí chỉ dùng cá nhân và phải ghi nguồn |
| Nhân bản giọng | Có, chỉ tiếng Việt | Có, từ gói Starter |
| API | Trong gói trả phí | Có |

Nguồn: [Vbee: so sánh và chi phí](https://vbee.vn/blog/ai-tools/so-sanh-vbee-aivoice-va-naturalreader/) · [Vbee: bảng giá](https://vbee.vn/pricing) · [ElevenLabs: Text to Speech](https://elevenlabs.io/text-to-speech) · [Quasa: Vbee hay ElevenLabs](https://quasa.io/vi/media/vbee-hay-elevenlabs-hop-hon-khi-cam-xuc-va-giong-vung-mien-doi-dau)

**Video bật kiếm tiền hoặc làm cho khách là dùng thương mại.** Đừng dùng giọng tạo từ gói miễn phí cho loại video đó.

## Ghép vào video

1. Viết lời bằng `yt-script`. Đổi số, đơn vị và chữ viết tắt thành cách đọc: "30%" thành "ba mươi phần trăm".
2. Tạo giọng ở Vbee hoặc ElevenLabs. Tải WAV nếu có, không thì MP3 chất lượng cao nhất.
3. Đặt tên tệp có chữ `loi-doc`, ví dụ `loi-doc.mp3`, rồi bỏ vào thư mục cảnh quay.
4. Dùng skill `dung-tu-thu-muc`: nó xếp tệp này vào rãnh lời đọc, tự hạ nhạc nền và làm phụ đề theo giọng.

Muốn trợ lý AI gọi thẳng ElevenLabs: cài [skill chính thức](https://github.com/elevenlabs/skills) (MIT). Vbee chưa có skill chính thức mà chúng tôi tìm thấy; hãy dùng trang web hoặc API của họ. Khoá API để trong biến môi trường, không dán vào chat.

## Trước khi đăng

- Nghe hết một lượt: tên riêng, từ tiếng Anh, dấu hỏi và ngã là chỗ hay sai nhất.
- Chỉ nhân bản giọng của bạn, hoặc của người đã đồng ý bằng văn bản.
- YouTube yêu cầu khai báo khi giọng nhân bản khiến người thật "nói" điều họ không nói. Nhân bản giọng chính mình để lồng tiếng thì không cần ([YouTube](https://support.google.com/youtube/answer/14328491?hl=en)).
