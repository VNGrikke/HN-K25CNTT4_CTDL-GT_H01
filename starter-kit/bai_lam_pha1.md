# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên: Nguyen Van Vuong**
- **Lớp:K25 CNTT4**
- **Link repository:https://github.com/VNGrikke/HN-K25CNTT4_CTDL-GT_H01**
- **Hệ điều hành (Windows/macOS): window**
- **Phiên bản Python (gõ `python --version`):Python 3.14.5**

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_don_giat | O(n)| truong hop ko tim thay don hoac don o cuoi ds|
| loc_trung | O(n^2)| tat ca cac don deu khong trung if phai kiem tra  het ds ket_qua|
| goi_het | O(n)| vong lap while chay n buoc va  2 thao tac ben trong chi ton O(1) buoc|

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] huy_nhan
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [ ] hoan_tac đẩy thao tác vào _lam_lai
- [ ] lam_lai
- [ ] dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
if len(ma) == 1:
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân
voi truong hop mang chan thi se bo qua dieu kien len(ma) == 1 dan den khi len(ma) = 0 thi se khong the lay gia tri o vi tri 0 va -1 de so sanh

