# Tệp ke-hoach.json

```json
{
  "ten": "Một ngày ở Đà Lạt",
  "khung": "9:16",
  "fps": 30,
  "canh": [
    {"clip": "c03", "vao": 5.2, "ra": 8.0, "ly_do": "nụ cười, mở đầu"},
    {"clip": "c01", "vao": 0.7, "ra": 4.2, "lech": 0.3},
    {"clip": "c02", "vao": 2.0, "ra": 6.0, "toc_do": 2, "am": 0},
    {"clip": "p01", "vao": 0, "ra": 2.5, "cach": "dem"}
  ],
  "loi_doc": {"clip": "a01", "bat_dau": 0.5, "am": 1},
  "nhac": {"clip": "a02", "tu": 10, "am": 0.25}
}
```

| Trường | Nghĩa | Mặc định |
|---|---|---|
| `khung` | `16:9`, `9:16`, `1:1`, `4:5` | bắt buộc |
| `fps` | 24, 25, 30, 50, 60 | 30 |
| `clip` | mã trong `quet.json`: `c` video, `p` ảnh, `a` âm thanh | bắt buộc |
| `vao`, `ra` | giây trong tệp gốc | bắt buộc |
| `cach` | `cat`: cắt cho đầy khung. `dem`: giữ trọn hình, nền mờ | `cat` |
| `lech` | khi `cat`: 0 giữ mép trái, 1 giữ mép phải | 0.5 |
| `toc_do` | 0.5 đến 4 | 1 |
| `am` | âm lượng tiếng gốc, 0 là tắt | 1 |
| `loi_doc` | lời đọc riêng; phụ đề sẽ theo lời này | không có |
| `nhac` | nhạc nền, `tu` là giây bắt đầu; tự nhỏ lại khi có tiếng nói | không có |
| `ly_do` | ghi chú cho người đọc | |

Tệp âm thanh có tên chứa `loi`, `giong`, `voice` hoặc `doc` được xem là lời đọc khi tạo bản nháp.
