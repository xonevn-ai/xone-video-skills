# XONE Video Skills

Bộ skill AI miễn phí để làm video và viết bài hướng dẫn, ưu tiên tiếng Việt. Do [XONE](https://xone.vn) tuyển chọn và duy trì, dùng được mà không cần tài khoản XONE. · [English](README.en.md)

**31 skill đóng gói sẵn** từ 6 dự án mã nguồn mở và 5 skill của XONE, đều theo giấy phép MIT hoặc Apache 2.0. Thêm 9 dự án chỉ dẫn link, vì giấy phép, chi phí hoặc dung lượng. Danh sách và số đo: [catalog.json](catalog.json).

## Cài vào Claude Code

```bash
git clone https://github.com/xonevn-ai/xone-video-skills
cd xone-video-skills
bash scripts/cai-dat.sh                 # 15 skill nên dùng, vào ~/.claude/skills
bash scripts/cai-dat.sh --tat-ca        # cả 31 skill
bash scripts/cai-dat.sh yt-script       # chỉ skill bạn chọn
```

Script không ghi đè skill đã có và không tải gì từ mạng. Mở phiên mới rồi nhắn: *"Lên kế hoạch một video YouTube 5 phút về …"*.

Dùng trên claude.ai: nén một thư mục trong `skills/` thành ZIP rồi tải lên phần Skills ([hướng dẫn chính thức](https://support.claude.com/en/articles/12512180)). Các skill cần FFmpeg hoặc dựng hình chạy tốt nhất trong Claude Code trên máy tính.

## Chọn nhanh

| Bạn cần | Skill |
|---|---|
| Không biết bắt đầu từ đâu | `video-dieu-phoi` |
| Chọn đề tài theo bằng chứng, xem xu hướng, tìm cảnh quay miễn phí | `chon-de-tai` |
| Phân tích một video hay, rồi làm bản mới với nhân vật của bạn | `phan-tich-video` |
| **Thả cả thư mục video quay sẵn, AI xem, đề xuất, ghép, xuất MP4 hoặc chuyển CapCut** | `dung-tu-thu-muc` |
| Kịch bản, tiêu đề, thumbnail | `yt-script`, `yt-package` |
| Cắt, phụ đề, âm lượng | `ffmpeg-skill` |
| Đồ hoạ chuyển động | `hyperframes` |
| Phim siêu thực, điện ảnh | `cinematic-video` |
| Shorts từ video dài | `yt-shorts`, `shorts` |
| Xem vì sao người xem bỏ đi | `yt-retention` |
| Người soát độc lập trước khi đăng | agent `soat-video` |

## Cần biết trước

- **Đã chạy thử:** `dung-tu-thu-muc` trên cảnh thử có lời tiếng Việt, clip ngang và dọc, ảnh, nhạc, lời đọc. Trong skill bên thứ ba, mới chạy thử `ffmpeg-skill`; phần còn lại được chọn sau khi đọc mã, giấy phép và bài thử nghiệm của bên khác.
- **`yt-script` chấm điểm câu mở đầu chỉ đúng với tiếng Anh.** Đừng dùng điểm đó cho tiếng Việt.
- **`shorts` dùng Remotion:** miễn phí cho cá nhân và nhóm tối đa 3 người, công ty lớn hơn phải mua giấy phép.
- **HyperFrames gửi số liệu sử dụng** theo mặc định ngoài châu Âu. Tắt: `npx hyperframes telemetry disable`.

## Tài liệu

- **[Từ thư mục video quay sẵn đến video hoàn chỉnh](docs/vi/dung-video-tu-thu-muc.md)** · [English](docs/en/folder-to-video.md)
- **[Chọn đề tài: ví dụ thật từ đầu đến cuối](docs/vi/chon-de-tai.md)** · [English](docs/en/topic-research.md)
- **[Phân tích một video hay để làm bản của riêng bạn](docs/vi/phan-tich-video.md)** · [English](docs/en/video-breakdown.md)
- [Hướng dẫn cho YouTuber và nhà sáng tạo](docs/vi/huong-dan-creator.md) · [English](docs/en/creator-guide.md)
- [Chọn giọng đọc: Vbee, ElevenLabs hay giọng thật](docs/vi/giong-doc.md) · [English](docs/en/voiceover.md)
- [Nguồn tham khảo và những gì đã kiểm](docs/nguon-tham-khao.md)
- [Ghi công và giấy phép](THIRD_PARTY_NOTICES.md)

## Kết nối XONE (tuỳ chọn)

[XONE](https://xone.vn) là nền tảng âm nhạc Việt Nam có công cụ tạo ảnh, video và kho nhạc. Trợ lý AI có thể dùng các công cụ đó qua MCP. Cách kết nối, điều kiện tài khoản và chi phí: [xone.vn/huong-dan/api](https://xone.vn/huong-dan/api). Tạo ảnh và video qua XONE tốn tín chỉ. Các skill ở đây không tự gọi XONE khi bạn chưa kết nối.

## Giấy phép

Phần do XONE viết: [MIT](LICENSE), không bao gồm tên và logo XONE. Mỗi skill của bên thứ ba giữ giấy phép riêng trong thư mục của nó. XONE không liên kết với các tác giả đó.

## Góp ý

Mở Issue nếu skill lỗi, nguồn đổi giấy phép, hoặc bạn có skill hay muốn đề xuất.

## Cập nhật

Mỗi nguồn ghi kèm mã commit trong `catalog.json`. Khi nâng bản: đọc thay đổi, chép lại thư mục, sửa commit, chạy `python3 scripts/kiem-tra.py`.
