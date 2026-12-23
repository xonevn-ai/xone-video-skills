# Phân tích một video hay để làm bản của riêng bạn

Skill: `phan-tich-video`. Dùng khi bạn thấy một video chạm cảm xúc và muốn làm được như thế, bằng câu chuyện và nhân vật của mình.

1. Gửi link hoặc tệp. Tệp cho số đo chính xác hơn link.
2. AI chia cảnh, đo nhịp và màu, tìm cử chỉ hoặc đồ vật quay lại nhiều lần, rồi chỉ ra điểm yếu.
3. AI viết ý tưởng mới: giữ cách kể, thay nhân vật, bối cảnh, cử chỉ, lời và cái kết.
4. Gửi 3–6 ảnh rõ mặt của bạn (chính diện, nghiêng, toàn thân) nếu bạn là nhân vật.
5. Duyệt bảng nhân vật và một cảnh thử trước khi làm cả phim.

**Câu lệnh:** *"Dùng phan-tich-video xem [link]. Cho tôi biết vì sao nó cảm động, chỗ nào yếu, rồi viết bản mới với tôi là nhân vật chính."*

Chỉ đo tệp: `python3 skills/phan-tich-video/scripts/mo.py video.mp4` (cần FFmpeg, `pip install numpy pillow`).

Đo diễn xuất và so bản của bạn với video mẫu: `python3 skills/phan-tich-video/scripts/cu-dong.py ban-cua-ban.mp4 video-mau.mp4` (cần thêm `pip install opencv-python-headless`). Công cụ trừ chuyển động máy quay, rồi chỉ ra cảnh nào người và vật gần như đứng yên.

**Thử tắt tiếng trước khi đăng.** Người lạ xem không có tiếng phải trả lời được: họ là ai, điều gì gắn họ với nhau, cử chỉ nào quay lại, thời gian trôi thế nào, câu cuối trả lời điều gì. Phải nhờ lời dẫn mới hiểu thì sửa hình trước.

**Muốn mổ xẻ từng cảnh:** cài thêm [rea-video](https://github.com/JuneYaooo/rea-video) (Apache-2.0) trong môi trường riêng. Nhãn của nó là phỏng đoán từ hình ảnh, cần người hoặc AI xem lại.

**Giới hạn:** AI không nghe được nhạc. Công cụ có thể sót cảnh chuyển mờ chồng. Đừng dùng lại khung hình, nhạc, lời hay gương mặt trong video gốc.
