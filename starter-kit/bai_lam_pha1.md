# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên: Nguyễn Khánh Hoàng**
- **Lớp: CNTT04**
- **Link repository: https://github.com/BTVNNHIEUV/HN-K25-CNTT04_CTDL-GT_H01**
- **Hệ điều hành (Windows/macOS): Windows 11**
- **Phiên bản Python (gõ `python --version`): Python 3.14.4**

## 4.1. Phân tích độ phức tạp


| Hàm      | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                |
| --------- | --------------------------------------- | ------------------------------------------------- |
| tim_may   | O(n)                                    | vì phải duyệt từng phần                      |
| loc_trung | O(n^2)                                  | vì lồng 2 vòng lặp vào nhau để tìm trùng |
| goi_het   | O(n^2)                                  | vì duyệt từ cuối về đầu                    |

## 4.2. Hàng máy chờ kiểm tra

> Chấm trực tiếp trên file phonedoc/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x]  enqueue
- [x]  dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x]  size

## 4.3. Lịch bảo hành có nút Hoàn tác

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [x]  huy_bao_hanh
- [x]  hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [x]  hoan_tac đẩy thao tác vào _lam_lai
- [x]  lam_lai
- [x]  dat_bao_hanh, huy_bao_hanh xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file phonedoc/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
"AB"
```

### b) Tên lỗi Python báo

```text
RecursionError
```

### b) Nguyên nhân

Vì chuỗi độ dài chẵn khi cắt dần từ ngoài vào sẽ trở thành chuỗi rỗng làm hàm gọi đệ quy vô hạn
