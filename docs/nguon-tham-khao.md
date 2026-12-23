# Nguồn tham khảo / References

Truy cập ngày 22-23/12/2026. Số liệu từng skill và mã commit: [catalog.json](../catalog.json).

## Dự án đã đọc mã khi thiết kế `dung-tu-thu-muc`

Skill này do XONE viết mới, không chép mã từ các dự án dưới đây.

| Dự án | Giấy phép | Học được gì |
|---|---|---|
| [browser-use/video-use](https://github.com/browser-use/video-use) | MIT | Đọc video qua lời chép và khung hình; tự kiểm ở từng vết cắt |
| [znyupup/ai-video-editing-skill](https://github.com/znyupup/ai-video-editing-skill) | MIT | Luồng dựng vlog từ thư mục cảnh quay |
| [nickhuangcyh/cutmatic](https://github.com/nickhuangcyh/cutmatic) | MIT | Tách vai đạo diễn, dựng, soát |
| [renezander030/capcut-cli](https://github.com/renezander030/capcut-cli) | MIT | Định dạng dự án CapCut và tình trạng từng phiên bản |

## Bài đánh giá skill video

- [Keyframes: chấm điểm skill video](https://getkeyframes.com/blogs/guides/claude-video-skills). Tác giả có bán sản phẩm cùng loại.
- [The Tool Nerd: thử 9 skill với một chủ đề](https://www.thetoolnerd.com/p/best-claude-skills-explainer-videos)
- [AgentCraft: skill cho YouTube](https://agentcraft.dev/en/skills/youtube/)
- [The For Loops: 12 skill đồ hoạ chuyển động](https://theforloops.com/posts/claude-code-skills-ai-motion-video)

## Tài liệu chính thức

- YouTube: [khai báo nội dung AI](https://support.google.com/youtube/answer/14328491?hl=en) · [chính sách kiếm tiền](https://support.google.com/youtube/answer/1311392?hl=en)
- CapCut: [nhập phụ đề](https://www.capcut.com/help/how-to-import-subtitles)
- Remotion: [câu hỏi về giấy phép](https://www.remotion.dev/docs/license/faq.md)
- ElevenLabs: [Text to Speech và quyền dùng](https://elevenlabs.io/text-to-speech)
- Vbee: [bảng giá](https://vbee.vn/pricing) · [chi phí và quyền dùng thương mại](https://vbee.vn/blog/ai-tools/so-sanh-vbee-aivoice-va-naturalreader/)
- Claude: [dùng skill](https://support.claude.com/en/articles/12512180)

## Đã kiểm gì, ngày 23/12/2026

Cảnh thử là video ngắn 4 đến 10 giây, giọng tiếng Việt tổng hợp, trên Linux.

| Phần | Kết quả |
|---|---|
| `dung-tu-thu-muc`: quét đến render | Chạy trọn, hai kiểu dựng (dọc có lời gốc, ngang có lời đọc riêng), âm lượng −14,3 LUFS, tệp gốc không đổi |
| `phan-tich-video`: `mo.py` | Khớp 11/11 cảnh ở phim đã biết điểm cắt. Hai phim rất tối: bắt đúng mọi điểm cắt trừ một chỗ nối hai cảnh gần giống nhau ở mỗi phim |
| Chép lời, 5 câu | `large-v3-turbo` đúng hết chữ; `small` và `medium` sai vài từ |
| Gói CapCut | `capcut-cli` 0.39.2 dựng thành dự án 4 rãnh, 0 lỗi. **Chưa mở trong ứng dụng CapCut** |
| `ffmpeg-skill`: phụ đề, bỏ khoảng lặng, âm lượng | Chạy đúng, dấu tiếng Việt đủ |
| Mac, Windows, cảnh HDR, giọng người thật, thư mục dài | **Chưa thử** |
| Các skill bên thứ ba còn lại | **Chưa chạy**, chỉ đọc mã và giấy phép |
