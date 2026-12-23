# Làm tiếp trong CapCut

Kiểm tra ngày 23/12/2026. CapCut không có API công khai và không nhập timeline từ phần mềm khác. Có hai đường.

## Đường A: gói clip và phụ đề (mặc định)

`dung/capcut` chứa clip đã cắt, đánh số theo thứ tự, `phu-de.srt`, nhạc, lời đọc và `DOC-TRUOC.txt`. Kéo vào CapCut máy tính, xếp theo tên, rồi nhập phụ đề ở **Captions > Add captions > Import file**. Đây là chức năng chính thức của CapCut bản máy tính và web; bản điện thoại chưa nhập được tệp phụ đề ([CapCut](https://www.capcut.com/help/how-to-import-subtitles)). Muốn làm trên điện thoại, nhập ở máy tính trước rồi đồng bộ.

## Đường B: tạo sẵn dự án (thử nghiệm)

[capcut-cli](https://github.com/renezander030/capcut-cli) (MIT, không chính thức) đọc `capcut-cli.json` và ghi thành dự án có đủ rãnh hình, lời, nhạc, chữ. Định dạng dự án của CapCut không được công bố nên có thể hỏng sau một bản cập nhật.

| Bản CapCut quốc tế | Tình trạng theo capcut-cli |
|---|---|
| 9.3, 9.5 | Có người dùng báo mở được |
| 9.8 | Mở được, chưa ai xác nhận lưu và mở lại |
| 10 trở lên | Được báo là từ chối dự án do công cụ ngoài tạo: dùng đường A |

Nguồn: [bảng phiên bản của capcut-cli](https://github.com/renezander030/capcut-cli/blob/master/docs/version-support.md).

Cách an toàn nhất: trong CapCut tạo một dự án trống, thoát hẳn CapCut, rồi chạy trong thư mục `dung/capcut`:

```bash
npx capcut-cli compile capcut-cli.json --into "ĐƯỜNG_DẪN_DỰ_ÁN_TRỐNG" --active-timeline --check
npx capcut-cli compile capcut-cli.json --into "ĐƯỜNG_DẪN_DỰ_ÁN_TRỐNG" --active-timeline
```

Thư mục dự án: Mac `~/Movies/CapCut/User Data/Projects/com.lveditor.draft`, Windows `%LOCALAPPDATA%\CapCut\User Data\Projects\com.lveditor.draft`. Không dùng `--force-write` khi công cụ từ chối. Không ghi vào dự án đang có nội dung.

Đã thử: `capcut-cli` 0.39.2 dựng gói này thành dự án 4 rãnh, 0 lỗi. Chưa thử mở trong ứng dụng CapCut.
