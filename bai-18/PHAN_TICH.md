# Phân tích và thiết kế: kế hoạch tiết kiệm góp tăng dần

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `savings_schedule(balance, goal, monthly, step)` | `balance`, `goal`, `monthly`, `step` (số nguyên `int`) | Danh sách các bộ `(tháng, số dư cuối tháng)` tới khi đạt `goal` | `balance >= goal` -> `[]`; quá 600 tháng -> `None` |
| `months_needed(balance, goal, monthly, step)` | `balance`, `goal`, `monthly`, `step` (số nguyên `int`) | Số tháng cần góp (`int`) | `balance >= goal` -> `0`; quá 600 tháng -> `None` |
| `plan_message(balance, goal, monthly, step)` | `balance`, `goal`, `monthly`, `step` (số nguyên `int`) | `Cần <n> tháng, tháng cuối góp <tiền>đ, số dư <tiền>đ.` | `goal <= 0` hoặc `balance < 0` -> `Dữ liệu không hợp lệ.`; `balance >= goal` -> `Đã đủ mục tiêu.`; quá 600 tháng -> `Không đạt mục tiêu trong 600 tháng, hãy tăng mức góp.` |

## 2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp

| Hàm | Cơ sở | Phần ghép | Tiến về cơ sở | Độ sâu lớn nhất |
|---|---|---|---|---|
| `savings_schedule` (nếu viết đệ quy) | 1. `balance >= goal` trả về `[]`; 2. `thang > 600` trả về `None` | Ghép `[(thang, so_du_moi)]` vào đầu danh sách kết quả của `thang + 1` (nếu khác `None`) | Biến `thang` tăng thêm 1 sau mỗi lần gọi nên sẽ vượt 600 nếu chưa đạt mục tiêu | 601 tầng |
| `months_needed`, `plan_message` (viết tuần tự) | — | Gọi lại `savings_schedule`, lấy độ dài `len(lich)` và phần tử cuối `lich[-1]` | — | 1 tầng |

Hai hàm `months_needed` và `plan_message` không dùng đệ quy vì chỉ cần dùng lại danh sách lịch mà `savings_schedule` đã tính sẵn, viết tuần tự bằng câu lệnh `if/else` sẽ đơn giản và dễ đọc hơn.

## 3. Đệ quy hay vòng lặp cho savings_schedule; giới hạn 600 tháng

Nếu viết `savings_schedule` bằng đệ quy theo từng tháng thì hàm dừng khi `balance >= goal` hoặc `thang > 600`, biến `thang` tăng 1 mỗi bước nên độ sâu call stack tối đa là 601 tầng. Dù 601 tầng vẫn chạy được dưới mức giới hạn 1000 của Python, hàm được chọn viết bằng vòng lặp `for` để không tốn bộ nhớ call stack ($O(1)$) và tránh bị lỗi `RecursionError` nếu sau này tăng giới hạn lên vài nghìn tháng.

## 4. Chạy tay bẫy 2

| Tháng | Mức góp | Có góp? | Số dư |
|---|---|---|---|
| 1 | -200.000đ | Không | 0đ |
| 2 | -100.000đ | Không | 0đ |
| 3 | 0đ | Không | 0đ |
| 4 | 100.000đ | Có | 100.000đ |

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ |
|---|---|---|
| `savings_schedule` | O(m) (tối đa 600 vòng) | O(m) (lưu danh sách tối đa 600 phần tử; stack $O(1)$) |
| `months_needed` | O(m) | O(m) (do gọi `savings_schedule`) |
| `plan_message` | O(m) | O(m) (do gọi `savings_schedule`) |

## Nghiên cứu mở rộng

Giới hạn độ sâu đệ quy, rủi ro khi nâng giới hạn:
Hàm `sys.getrecursionlimit()` cho biết số lần gọi đệ quy lồng nhau tối đa mà Python cho phép (mặc định là `1000`) để bảo vệ chương trình khỏi lỗi đệ quy vô hạn. Nếu dùng `sys.setrecursionlimit()` đặt con số quá lớn, bộ nhớ ngăn xếp của hệ điều hành có thể bị tràn trước khi chạm giới hạn của Python, làm chương trình sập đột ngột (Segmentation Fault) mà không kịp báo lỗi `RecursionError`.

| Giới hạn | Độ sâu chạy được |
|---|---|
| mặc định | 994 |
| 5.000 | 4.994 |

Phiên bản Python: Python 3.10

Đề xuất khi nâng lên 5.000 tháng: Nên dùng vòng lặp (`for` hoặc `while`) cho hàm `savings_schedule` để chạy được 5.000 tháng (hoặc nhiều hơn) mà không tốn call stack và không phải chỉnh `sys.setrecursionlimit()`.

