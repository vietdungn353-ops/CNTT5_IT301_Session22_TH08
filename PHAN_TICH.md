# Phân tích và thiết kế: kỳ dòng tiền thấp nhất Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem dòng tiền từng ngày | Lựa chọn `"1"` (`str`) | Dòng tiền định dạng có dấu và `Có <n> ngày` | Danh sách rỗng vẫn in `Có 0 ngày` |
| 2. Chọn giải pháp | `"1"` hoặc `"2"` (`str`, cho phép khoảng trắng) | `Đang dùng giải pháp <1 hoặc 2>` | `Lỗi: Giải pháp phải là 1 hoặc 2` |
| 3. Tìm kỳ thấp nhất | Độ dài kỳ `k` (`str`) | `Kỳ <k> ngày: ngày <s> đến <e>, dòng tiền ròng <tổng> triệu` | `Lỗi: Số ngày phải là số nguyên từ 1 đến <n>`; `k` sai trong hàm trả `None` |
| 4. Tìm cho nhiều độ dài kỳ | Chuỗi `"3; 5; 7"` (`str`) | Mỗi độ dài 1 dòng `show_period` | `Lỗi: Chưa nhập số ngày nào`; `Lỗi: Số thứ <m>: Số ngày phải là số nguyên từ 1 đến <n>` |
| 5. Đo so sánh hai giải pháp | Lựa chọn `"5"` (`str`) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` | `benchmark` chạy đủ `2000, 4000, 8000` |
| 6. Thoát | Lựa chọn `"6"` (`str`) | `Tạm biệt!` | Nhập ngoài `1-6`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo `flows = make_flows()`, mặc định `current_version = 2`, `current_find = choose("2")`.
2. Vòng lặp `while True`:
   - Gọi `show_menu()`, đọc `choice = input("Chọn chức năng (1-6): ").strip()`.
   - `1`: in danh sách dòng tiền có dấu và số ngày.
   - `2`: gọi `choose(pick)`, cập nhật `current_find` và `current_version`, in trạng thái.
   - `3`: kiểm tra `k` bằng `check_days`, gọi `current_find(flows, k)`, in bằng `show_period`.
   - `4`: gọi `scan_many(current_find, flows, raw_list)`, in từng kỳ.
   - `5`: gọi `benchmark()`, in bảng 3 mốc `n`.
   - `6`: in `Tạm biệt!` và `break`.
   - Khác: in thông báo lựa chọn không hợp lệ.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

- **Giải pháp 1 (`worst_period_v1`)**: Với mỗi chỉ số bắt đầu `start`, cộng lại `k` phần tử liên tiếp.
- **Giải pháp 2 (`worst_period_v2`)**: Tính tổng cửa sổ đầu `flows[:k]`, sau đó trượt từng bước: `current_total += flows[right] - flows[right - k]`.
- **Kỷ lục ban đầu**: Phải là tổng của cửa sổ đầu tiên (`sum(flows[:k])`), **không được là `0`**. Nếu khởi tạo `best_total = 0` rồi chỉ cập nhật khi `total < best_total`, trường hợp mọi tổng đều dương (như `[4, 9, 6]`, `k = 2` có tổng `13`) sẽ không có kỳ nào thỏa mãn và trả sai.
- **Công thức đổi `right` sang ngày bắt đầu (tính từ 1)**: Cửa sổ kết thúc tại `right` có độ dài `k` nên chỉ số bắt đầu 0-based là `right - k + 1`; đổi sang ngày 1-based là `(right - k + 1) + 1 = right - k + 2`.

```text
Ngày:    1    2    3    4    5    6    7    8   ...
Flows: [+12,  -5,  -8, +20,  -3, -15,  -9, -17, ...]
        [--- kỳ 1 ---]
                       [--- kỳ 6: -41 ---]
```

Mã giả `worst_period_v2`:

```text
n = len(flows)
if k <= 0 or k > n: return None
total = sum(flows[:k])
best_start, best_total = 1, total
for right in range(k, n):
    total += flows[right] - flows[right - k]
    if total < best_total:
        best_total = total
        best_start = right - k + 2
return best_start, best_total
```

## 4. Chạy tay giải pháp 2 với kỳ 3 ngày

| Kỳ | Ngày thêm vào | Ngày bỏ ra | Tổng | Kỷ lục |
|---|---|---|---|---|
| 1 (ngày 1-3) | - | - | `+12 + (-5) + (-8) = -1` | `(1, -1)` |
| 2 (ngày 2-4) | ngày 4 (`+20`) | ngày 1 (`+12`) | `+7` | `(1, -1)` |
| 3 (ngày 3-5) | ngày 5 (`-3`) | ngày 2 (`-5`) | `+9` | `(1, -1)` |
| 4 (ngày 4-6) | ngày 6 (`-15`) | ngày 3 (`-8`) | `+2` | `(1, -1)` |
| 5 (ngày 5-7) | ngày 7 (`-9`) | ngày 4 (`+20`) | `-27` | `(5, -27)` |
| 6 (ngày 6-8) | ngày 8 (`-17`) | ngày 5 (`-3`) | `-41` | `(6, -41)` |

## 5. Số âm và cửa sổ trượt

**Có, vẫn đúng hoàn toàn.** Phép cộng và phép trừ trên số nguyên có tính kết hợp và giao hoán bất kể dấu: `(a + b + c) - a + d = b + c + d`. Dấu âm chỉ làm giá trị `current_total` giảm xuống khi thêm số âm hoặc bỏ số dương, không phá vỡ bất biến của cửa sổ độ dài `k`.

## 6. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | Chậm khi `k` lớn ($O(n \cdot k)$) | Rất nhanh ($O(n)$) |
| Bộ nhớ | $O(1)$ | $O(1)$ |
| Độ dễ đọc | Rất trực quan, dễ đối chiếu | Gọn, cần hiểu công thức trượt |
| Dễ bảo trì | Dễ kiểm chứng cho dữ liệu nhỏ | Dễ mở rộng cho luồng dữ liệu lớn |
| Phù hợp bối cảnh | Chỉ dùng làm mốc đối chiếu/kiểm thử | Phù hợp lịch sử 300.000 ngày |

Phiên bản Python, máy đo: *(điền thông tin máy khi chạy `python kiem_tra_2.py` trên máy bạn)*

## 7. Lựa chọn

Chọn **Giải pháp 2 (`worst_period_v2`)** làm mặc định vì giữ bộ nhớ $O(1)$ nhưng giảm thời gian từ $O(n \cdot k)$ xuống $O(n)$, đáp ứng yêu cầu 300.000 ngày trong 2 giây; giữ Giải pháp 1 để đối chiếu kết quả khi cần.
