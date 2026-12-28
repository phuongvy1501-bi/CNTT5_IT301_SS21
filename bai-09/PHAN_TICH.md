# Phân tích và thiết kế: tra cứu hàng loạt mã vận đơn

## 1. Input / Output

Quy ước: `codes` là list mã vận đơn (`str`); `queries` là list các mã cần tra (`str`, nhập tay nên có thể dư khoảng trắng, viết thường, hoặc rỗng). Hàm nghiệp vụ không `input()`/`print()` và không sửa `codes`, `queries`.

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `is_strictly_sorted` | `codes`: `list[str]` | `bool`: `True` nếu mỗi mã **nhỏ hơn hẳn** mã đứng sau. `["GH10021", "GH10047", "GH10052"]` -> `True` | Bẫy 2: đảo thứ tự `["GH10047", "GH10021"]` -> `False`; trùng `["GH10021", "GH10021"]` -> `False`. Bẫy 3: `[]` và `["GH1"]` (không có cặp nào) -> `True` |
| `find_code` | `codes`: `list[str]` tăng ngặt; `code`: `str` (đã chuẩn hóa) | `(vị trí, số bước)`; số bước là số lần xét `codes[mid]`, kể cả lần tìm thấy. Ví dụ `find_code(CODES, "GH10230")` -> `(7, 4)` | Không có: `(None, số bước)` (`GH10100` -> `(None, 3)`). Bẫy 3: list rỗng -> `(None, 0)` (không xét lần nào). Bẫy 4: mã đầu `(0, 3)`, mã cuối `(7, 4)`, nhỏ hơn mọi mã `(None, 3)`, lớn hơn mọi mã `(None, 4)`; list một mã đúng -> `(0, 1)` |
| `lookup_report` | `codes`: `list[str]`; `queries`: `list[str]` | `list[str]`: mỗi lượt một dòng `GH10021: vị trí 0, 3 bước` hoặc `GH10100: không có, 3 bước`, dòng cuối `Tổng: <lượt> lượt, <bước nhị phân> bước nhị phân, <bước tuần tự> bước tuần tự` | Bẫy 1: `" gh10021 "` và `"GH10021"` là một mã, dòng báo cáo in mã **đã chuẩn hóa**. Mã rỗng sau chuẩn hóa -> dòng `(trống): bỏ qua`, không tính lượt. Bẫy 2: `codes` không tăng ngặt -> **một** dòng `Danh sách mã chưa xếp tăng dần hoặc có mã trùng`, không tra mã nào. Bẫy 3: `codes` rỗng -> mọi lượt `không có, 0 bước`; `queries` rỗng -> chỉ có dòng `Tổng: 0 lượt, 0 bước nhị phân, 0 bước tuần tự`. Bẫy 5: 100.000 mã, 10.000 lượt xong trong 2 giây, mỗi lượt không quá 17 bước |

Số bước tuần tự của một lượt (đếm theo công thức như `linear_search_dem` của Lesson 01, không chạy tuần tự thật): `vị trí + 1` nếu có, `len(codes)` nếu không có.

## 2. Giải thuật find_code và lưu đồ

- B1: `lo = 0`, `hi = len(codes) - 1`, `steps = 0`.
- B2: Nếu `lo > hi` (đoạn rỗng): trả `(None, steps)`.
- B3: `mid = (lo + hi) // 2`; `steps = steps + 1` (một lần xét `codes[mid]`).
- B4: Nếu `codes[mid] == code`: trả `(mid, steps)`.
- B5: Nếu `codes[mid] < code`: `lo = mid + 1` (bỏ nửa trái cùng `mid`); ngược lại `hi = mid - 1` (bỏ nửa phải cùng `mid`). Quay lại B2.

Bỏ luôn `mid` ở B5 (vì đã xét và khác `code`) bảo đảm đoạn ngắn đi ít nhất một phần tử nên hàm luôn dừng; list rỗng thì `hi = -1`, B2 trả ngay `(None, 0)`.

```mermaid
flowchart TD
    S([Bắt đầu]) --> I[lo = 0; hi = len codes - 1; steps = 0]
    I --> C{lo <= hi?}
    C -- không --> N([Trả None, steps])
    C -- có --> M[mid = lo + hi chia nguyên 2; steps = steps + 1]
    M --> E{codes mid == code?}
    E -- có --> F([Trả mid, steps])
    E -- không --> L{codes mid < code?}
    L -- có --> A[lo = mid + 1] --> C
    L -- không --> B[hi = mid - 1] --> C
```

## 3. Chạy tay tra GH10230

`codes` = `[GH10021, GH10047, GH10052, GH10088, GH10113, GH10160, GH10194, GH10230]` (vị trí 0 đến 7), tra `GH10230`:

| Vòng (bước) | lo | hi | mid | codes[mid] | So với GH10230 | Quyết định |
|---|---|---|---|---|---|---|
| 1 | 0 | 7 | 3 | GH10088 | nhỏ hơn | `lo = mid + 1` = 4 |
| 2 | 4 | 7 | 5 | GH10160 | nhỏ hơn | `lo = mid + 1` = 6 |
| 3 | 6 | 7 | 6 | GH10194 | nhỏ hơn | `lo = mid + 1` = 7 |
| 4 | 7 | 7 | 7 | GH10230 | bằng | trả `(7, 4)` |

Kết quả: vị trí **7**, **4 bước**, đúng dòng `GH10230: vị trí 7, 4 bước` của kịch bản. Một số mã khác trên kịch bản: `GH10088` xét ngay `mid = 3` (1 bước); `GH10021` đi 3 bước (`mid` = 3, 1, 0); `GH10100` không có, 3 bước (`mid` = 3, 5, 4, rồi `lo = 4 > hi = 3`). Tổng: 1 + 3 + 4 + 3 = **11 bước nhị phân**; số bước tuần tự: 4 + 1 + 8 + 8 (không có thì `len(codes)` = 8) = **21**. Khớp dòng `Tổng: 4 lượt, 11 bước nhị phân, 21 bước tuần tự`.

## 4. Kiểm tra thứ tự một lần hay từng lượt

Tìm nhị phân chỉ đúng khi list tăng ngặt, nên cần kiểm tra thứ tự. Kiểm tra **một lần khi nạp** (đầu `lookup_report`) hay **trong từng lượt tra**? Với n mã và q lượt:

| Cách | Chi phí kiểm tra thứ tự | Chi phí tra | Tổng thời gian | n = 100.000, q = 10.000 |
|---|---|---|---|---|
| Kiểm tra **một lần** ở đầu | O(n) một lần | q x O(log n) | **O(n + q log n)** | khoảng 100.000 + 10.000 x 17 = 270.000 thao tác; đo: 1 lần kiểm tra mất khoảng 5,3 ms, cả báo cáo 0,038 giây |
| Kiểm tra **trong từng lượt** | q x O(n) | q x O(log n) | **O(q x n)** | khoảng 10.000 x 100.000 = 10⁹ thao tác; ước lượng 10.000 x 5,3 ms khoảng 53 giây |

Lý do chọn kiểm tra một lần:
1. List mã giao trong ngày **không đổi** trong suốt một lần đối soát (nạp một lần rồi tra), nên kết quả kiểm tra thứ tự của lượt đầu cũng đúng cho mọi lượt sau. Kiểm tra lại là lặp công việc vô ích.
2. Kiểm tra từng lượt tốn O(n) mỗi lượt, bằng đúng chi phí của tìm **tuần tự**, nên làm mất toàn bộ lợi ích của tìm nhị phân (O(log n) mỗi lượt): thời gian tổng chuyển từ O(n + q log n) về O(q x n).
3. Nếu list sai, mọi lượt đều không đáng tin, nên báo **một lần** ngay từ đầu và dừng (không tra gì) vừa nhanh vừa tránh ký nhầm biên bản thất lạc như đề kể.

## 5. Bộ dữ liệu thử

`CODES` = `[GH10021, GH10047, GH10052, GH10088, GH10113, GH10160, GH10194, GH10230]`. Kết quả mong đợi đã tính tay trước khi chạy (cách tính ở mục 3).

| # | Bẫy | Đầu vào | Kết quả mong đợi (tính tay) | Kết quả chạy thật |
|---|---|---|---|---|
| 1 | 1 | `lookup_report(CODES, [" gh10021 ", "GH10021"])` | hai dòng cùng `GH10021: vị trí 0, 3 bước` (mã in đã chuẩn hóa), `Tổng: 2 lượt, 6 bước nhị phân, 2 bước tuần tự` (6 = 3 + 3; 2 = 1 + 1) | đúng như mong đợi |
| 2 | 2 | `lookup_report(["GH10047", "GH10021"], ["GH10021"])`; `lookup_report(["GH10021", "GH10021"], ["GH10021"])` | cả hai: `['Danh sách mã chưa xếp tăng dần hoặc có mã trùng']` (một dòng, không tra mã nào) | đúng như mong đợi; `is_strictly_sorted` trả `False`, `False` |
| 3 | 3 | `lookup_report([], ["GH10021", "  "])` | `GH10021: không có, 0 bước`, `(trống): bỏ qua`, `Tổng: 1 lượt, 0 bước nhị phân, 0 bước tuần tự` (list rỗng: tuần tự = `len` = 0) | đúng như mong đợi |
| 4 | 3 | `lookup_report(CODES, [])` | chỉ `Tổng: 0 lượt, 0 bước nhị phân, 0 bước tuần tự` | đúng như mong đợi |
| 5 | 4 | `lookup_report(CODES, ["GH10001", "GH99999", "GH10021", "GH10230"])` (nhỏ hơn mọi mã, lớn hơn mọi mã, mã đầu, mã cuối) | `GH10001: không có, 3 bước` (mid = 3, 1, 0); `GH99999: không có, 4 bước` (mid = 3, 5, 6, 7); `GH10021: vị trí 0, 3 bước`; `GH10230: vị trí 7, 4 bước`; `Tổng: 4 lượt, 14 bước nhị phân, 25 bước tuần tự` (3 + 4 + 3 + 4 = 14; 8 + 8 + 1 + 8 = 25) | đúng như mong đợi |
| 6 | 4 | `find_code(CODES, "GH10021")`, `find_code(CODES, "GH10230")`, `find_code(["GH10021"], "GH10021")`, `find_code([], "X")` | `(0, 3)`, `(7, 4)`, `(0, 1)`, `(None, 0)` | đúng như mong đợi |
| 7 | 5 | 100.000 mã ngẫu nhiên tăng ngặt (hạt giống 19), 10.000 lượt (70% có trong list) | dưới 2 giây; 10.001 dòng; mỗi lượt không quá 17 bước (`floor(log2 100000) + 1 = 17`) | 0,038 giây; 10.001 dòng; số bước lớn nhất của một lượt là 17; `Tổng: 10000 lượt, 159565 bước nhị phân, 637790088 bước tuần tự` |
| 8 | 4, 1 | `lookup_report(CODES, ["GH10088", " gh10021 ", "GH10230", "GH10100", "  "])` (kịch bản của đề) | 4 dòng lượt, `(trống): bỏ qua`, `Tổng: 4 lượt, 11 bước nhị phân, 21 bước tuần tự` | đúng như mong đợi |

`python tra_cuu_hang_loat.py` in đúng kịch bản chạy thử và `pytest -q` xanh cả 5 test. Mình cũng đã kiểm tra `find_code` trên 2.000 list ngẫu nhiên: luôn trả đúng vị trí so với tìm tuần tự và số bước không vượt `floor(log2 n) + 1`.

## 6. Độ phức tạp

**`lookup_report`** với n mã và q lượt tra:
- kiểm tra thứ tự **O(n)** (một lần);
- mỗi lượt: chuẩn hóa mã O(độ dài mã) coi như hằng số, `find_code` **O(log n)**, cộng bước O(1);
- tổng thời gian **O(n + q log n)**; bộ nhớ phụ **O(q)** (list dòng báo cáo; các biến đếm O(1)).

(`find_code` chỉ O(log n) thời gian và O(1) bộ nhớ phụ; `is_strictly_sorted` O(n) thời gian, O(1) bộ nhớ phụ. Số bước tuần tự tính bằng công thức nên mỗi lượt chỉ O(1), không tốn O(n) như chạy tuần tự thật.)

**So tổng bước nhị phân với tuần tự khi n = 100.000, q = 10.000 (ước lượng):**
- Nhị phân: mỗi lượt nhiều nhất 17 bước (`floor(log2 100000) + 1 = 16 + 1`), trung bình khoảng 16, nên khoảng 10.000 x 16 = **160.000 bước**.
- Tuần tự: lượt có mã thì trung bình khoảng n / 2 = 50.000 bước; lượt không có mã thì đúng n = 100.000 bước. Với dữ liệu thử (70% có, 30% không): 0,7 x 50.000 + 0,3 x 100.000 = 65.000 bước mỗi lượt, nên khoảng 10.000 x 65.000 = **650 triệu bước**.
- Tỉ lệ: khoảng 650 triệu / 160 nghìn, tức **khoảng 4.000 lần**.

Số đo thật trên dữ liệu thử (xem dòng 7 của mục 5): **159.565 bước nhị phân** so với **637.790.088 bước tuần tự**, tỉ lệ khoảng 4.000 lần, khớp với ước lượng. Đó chính là con số mà dòng `Tổng:` của báo cáo cho trưởng bưu cục thấy.
