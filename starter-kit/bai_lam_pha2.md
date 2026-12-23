# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:Nguyen Van Vuong**
- **Lớp:K25-CNTT4**
- **Link repository:https://github.com/VNGrikke/HN-K25CNTT4_CTDL-GT_H01**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini): gemini**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:https://share.gemini.google/6plIlGQpo6gH**

## 4.6. Đơn giặt rời hàng chờ

> Chấm trực tiếp trên file cleanpro/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file cleanpro/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed, 1 warning in 0.02s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
1 warning in 0.02s
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Dung| |
| TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng | dung| |
| TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới | | |
| TH4. Mã đơn giặt không có trong hàng | | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n)| ko co hoac o cuoi stack|
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)| thay doi next cua noed dung truoc thanh None|

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

(Viết 1-2 câu – xoá dòng này)
