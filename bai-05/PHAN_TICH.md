# Phân tích lỗi: máy gom đơn đứng yên khi tra mã tuyến

Mã hiện tại (hai lỗi nằm ở hai dòng thu hẹp đoạn):

```python
while lo <= hi:
    mid = (lo + hi) // 2
    if routes[mid] == route:
        return mid
    elif routes[mid] < route:
        lo = mid          # (L1) không bỏ mid
    else:
        hi = mid          # (L2) không bỏ mid
return None
```

Ký hiệu: `routes = ["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]` (vị trí 0 đến 5). "Độ dài đoạn" là `hi - lo + 1`, ghi **trước → sau** quyết định của vòng đó.

## 1. Chạy tay find_route(routes, "TD-11"), giới hạn 5 vòng

| Vòng | lo | hi | mid | routes[mid] | Quyết định | Độ dài đoạn |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | Q1-07 | `Q1-07 < TD-11` nên `lo = mid` = 2 | 6 → 4 |
| 2 | 2 | 5 | 3 | Q3-02 | `Q3-02 < TD-11` nên `lo = mid` = 3 | 4 → 3 |
| 3 | 3 | 5 | 4 | TD-05 | `TD-05 < TD-11` nên `lo = mid` = 4 | 3 → 2 |
| 4 | 4 | 5 | 4 | TD-05 | `TD-05 < TD-11` nên `lo = mid` = 4 (**không đổi**) | 2 → 2 |
| 5 | 4 | 5 | 4 | TD-05 | giống hệt vòng 4: `lo = mid` = 4 | 2 → 2 |

Từ vòng 4 trở đi `lo = 4`, `hi = 5` đứng yên mãi: `lo <= hi` luôn đúng và không có `return`, nên máy treo (đúng hiện tượng "đứng yên, không in thêm dòng nào").

## 2. Câu hỏi soát lỗi trả lời "không"

Câu hỏi 3 (Lesson 03): **đoạn có ngắn đi ít nhất một phần tử sau mỗi vòng không?** Trả lời "**không**" **từ vòng 4**: đoạn còn hai phần tử (`lo = 4`, `hi = 5`), `mid = (4 + 5) // 2 = 4 = lo` (chia nguyên làm tròn xuống nên khi còn hai phần tử `mid` luôn bằng `lo`), `routes[4] < route` nên chạy `lo = mid`, tức `lo = 4`: không đổi, đoạn vẫn dài 2.

Dòng lệnh gây ra: **`lo = mid`** (nhánh `elif routes[mid] < route`). Nguyên nhân: `routes[mid]` đã được xét và đã biết khác `route`, nhưng dòng này vẫn giữ `mid` trong đoạn, nên khi `mid == lo` đoạn không thu hẹp. Sửa: `lo = mid + 1`.

## 3. Lỗi thứ hai (tra AA-00)

Chỉ sửa `lo = mid + 1`, giữ nguyên `hi = mid`, chạy `find_route(routes, "AA-00")` (`AA-00` nhỏ hơn mọi mã, nên luôn rẽ vào nhánh `hi`):

| Vòng | lo | hi | mid | routes[mid] | Quyết định | Độ dài đoạn |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | Q1-07 | `Q1-07 > AA-00` nên `hi = mid` = 2 | 6 → 3 |
| 2 | 0 | 2 | 1 | Q1-01 | `Q1-01 > AA-00` nên `hi = mid` = 1 | 3 → 2 |
| 3 | 0 | 1 | 0 | BT-02 | `BT-02 > AA-00` nên `hi = mid` = 0 | 2 → 1 |
| 4 | 0 | 0 | 0 | BT-02 | `BT-02 > AA-00` nên `hi = mid` = 0 (**không đổi**) | 1 → 1 |
| 5, 6, ... | 0 | 0 | 0 | BT-02 | lặp lại vòng 4 mãi | 1 → 1 |

**Hàm không dừng**: từ vòng 4, `lo = hi = 0` và `routes[0] != "AA-00"`, mà `hi = mid` giữ `hi = 0`, nên đoạn một phần tử không bao giờ thu về rỗng. Dòng lỗi thứ hai: **`hi = mid`** (nhánh `else`), sửa thành `hi = mid - 1` (khi đó vòng 4 cho `hi = -1`, `lo > hi`, trả `None`). Đây là lý do một kỹ sư sửa một dòng thì "máy chạy qua được vài tuyến rồi lại đứng yên ở tuyến khác": `TD-11` hết treo nhưng `AA-00` và mọi mã không có hoặc nhỏ hơn thì vẫn treo.

## 4. Vì sao Q1-07, BT-02, Q1-01 không bị treo

Hai lỗi chỉ làm treo khi đoạn **không còn thu hẹp được mà vẫn chưa tìm thấy** (đoạn hai phần tử với `lo = mid`, hoặc đoạn một phần tử không phải mã cần tìm). Ba mã này được **tìm thấy (`return mid`) trước khi** đoạn co tới trạng thái đó:

| Mã | Các vòng (mã cũ) | Kết quả |
|---|---|---|
| Q1-07 | vòng 1: `lo = 0`, `hi = 5`, `mid = 2`, `routes[2] = Q1-07` bằng mã tra | trả 2 ngay vòng đầu |
| Q1-01 | vòng 1: `mid = 2`, `Q1-07 > Q1-01` nên `hi = 2`. Vòng 2: `lo = 0`, `hi = 2`, `mid = 1`, `routes[1] = Q1-01` bằng | trả 1 sau 2 vòng |
| BT-02 | vòng 1: `mid = 2`, `hi = 2`. Vòng 2: `mid = 1`, `Q1-01 > BT-02` nên `hi = 1`. Vòng 3: `lo = 0`, `hi = 1`, `mid = 0`, `routes[0] = BT-02` bằng | trả 0 sau 3 vòng |

Ở mỗi vòng chưa dừng, các mã này đều rẽ nhánh `hi = mid` khi đoạn còn từ hai phần tử trở lên: lúc đó `mid < hi` (khi đoạn có từ hai phần tử trở lên) nên `hi = mid` vẫn làm `hi` giảm, đoạn vẫn ngắn đi. Nhánh `lo = mid` chưa từng chạy với chúng. Còn mọi mã **không có** hoặc nằm **ở nửa phải của đoạn hai phần tử** (như `TD-11`, phần tử thứ hai của đoạn `[TD-05, TD-11]`) đều rơi vào trạng thái kẹt. Kết luận: đợt kiểm thử trước chỉ dùng `Q1-07` (tìm thấy ngay ở `mid` vòng 1) nên không bao giờ chạm tới lỗi, báo đạt oan; test tốt phải gồm cả mã đầu, mã cuối, mã không có, list một và hai phần tử.

## 5. Vì sao hàm sau khi sửa luôn dừng

Sau khi sửa: nhánh `routes[mid] < route` đặt `lo = mid + 1`, nhánh còn lại đặt `hi = mid - 1`. Gọi `L = hi - lo + 1` là độ dài đoạn lúc đầu một vòng chưa tìm thấy; luôn có `lo <= mid <= hi` (vì `mid = (lo + hi) // 2` và `lo <= hi`).

- Nhánh `lo = mid + 1`: độ dài mới `hi - (mid + 1) + 1 = hi - mid`. Vì `mid >= lo`, `hi - mid <= hi - lo = L - 1`. Độ dài **giảm ít nhất 1**.
- Nhánh `hi = mid - 1`: độ dài mới `(mid - 1) - lo + 1 = mid - lo`. Vì `mid <= hi`, `mid - lo <= hi - lo = L - 1`. Độ dài **giảm ít nhất 1**.

Mỗi vòng chưa tìm thấy làm `L` (số nguyên không âm) giảm ít nhất 1, nên sau tối đa `L0` vòng (`L0 = len(routes)`) thì `L <= 0`, tức `lo > hi` và vòng lặp kết thúc (trả `None`); hoặc hàm đã `return mid` sớm hơn. Vậy hàm **luôn dừng**.

## 6. Số vòng nhiều nhất với 500 tuyến

Sau mỗi vòng chưa tìm thấy, đoạn còn lại có tối đa `⌊L / 2⌋` phần tử (phần lớn hơn trong hai phần hai bên `mid`, `mid` đã bị bỏ). Với 500 tuyến, độ dài tối đa của đoạn qua các vòng:

500 -> 250 -> 125 -> 62 -> 31 -> 15 -> 7 -> 3 -> 1 -> 0

Vòng 1 xét đoạn dài 500, vòng 2 dài ≤ 250, ..., vòng 9 xét đoạn dài ≤ 1; sau vòng 9 đoạn về 0. Vậy nhiều nhất **9 vòng**, đúng công thức `⌊log₂ n⌋ + 1 = ⌊8,97⌋ + 1 = 8 + 1 = 9` (vì 2⁸ = 256 ≤ 500 < 512 = 2⁹). Đã kiểm chứng bằng cách đếm vòng trên list 500 tuyến, thử mọi mã có và nhiều mã không có: nhiều nhất 9 vòng (list 1.000 tuyến thì 10).

## 7. Độ phức tạp

- **Thời gian O(log n)**: mỗi vòng làm đoạn giảm một nửa nên chỉ cần khoảng `log₂ n` vòng, mỗi vòng O(1). Tốt nhất O(1) (mã nằm đúng giữa list).
- **Bộ nhớ phụ O(1)**: chỉ dùng ba biến số nguyên `lo`, `hi`, `mid`, không tạo list mới, không đệ quy.

## 8. Bộ dữ liệu thử

`ROUTES` = `["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]`. Kết quả mong đợi đã tính tay (theo vị trí hoặc `None`).

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[]` (list rỗng), tra `"Q1-01"` | `None` (`hi = -1`, vòng lặp không chạy) | `None` |
| `["Q1-01"]` (một tuyến), tra `"AA-00"` (nhỏ hơn) | `None` | `None` |
| `["Q1-01"]`, tra `"ZZ-99"` (lớn hơn) | `None` | `None` |
| `["Q1-01"]`, tra `"Q1-01"` | `0` | `0` |
| `["Q1-01", "Q1-07"]` (hai tuyến), tra `"Q1-01"` | `0` | `0` |
| `["Q1-01", "Q1-07"]`, tra `"Q1-07"` | `1` | `1` |
| `ROUTES`, tra `"BT-02"` (tuyến đầu) | `0` | `0` |
| `ROUTES`, tra `"TD-11"` (tuyến cuối) | `5` | `5` |
| `ROUTES`, tra `"Q2-04"` (không có, nằm giữa list) | `None` | `None` |
| `ROUTES`, tra `"AA-00"` (nhỏ hơn mọi mã) | `None` | `None` |
| `ROUTES`, tra `"ZZ-99"` (lớn hơn mọi mã) | `None` | `None` |

Để so sánh, mã cũ (giới hạn 50 vòng) trên cùng các bộ này: treo ở các dòng 2, 3, 6, 8, 9, 10, 11 (mọi mã không có và mã nằm ở nửa phải của đoạn hai phần tử), chỉ đúng ở các dòng 1, 4, 5, 7. Sau khi sửa: `python gom_tuyen.py` in đúng 6 dòng của đề, `pytest -q` xanh cả 4 test, và kết quả khớp tìm tuần tự trên 3.000 list ngẫu nhiên.
