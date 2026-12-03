# Phân tích và thiết kế: xoay vòng lượt ưu tiên

## 1. Input / Output

Gọi `n = len(drivers)`. Hai hàm xoay chuẩn hóa số bước thành `shift = k % n`; với Python, kết quả modulo luôn không âm khi `n > 0`, nên `k` âm tự chuyển thành xoay phải tương đương. Cả hai hàm tạo list kết quả mới và giữ nguyên list đầu vào.

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi thường | Trường hợp biên / bẫy |
|---|---|---|---|
| `rotate_v1(drivers, k)` | `drivers`: list tài xế; `k`: số nguyên | List mới sau khi xoay trái `k % n` vị trí | `k == 0` hoặc bội của `n`: cùng thứ tự nhưng list mới; `k > n`: lấy phần dư; `k < 0`: xoay phải; list rỗng: `[]` |
| `rotate_v2(drivers, k)` | `drivers`: list tài xế; `k`: số nguyên | Cùng kết quả với `rotate_v1`, tạo bằng chỉ số modulo | Xử lý các bẫy như v1; list gốc không bị sửa |
| `next_round_message(drivers, k)` | List tài xế và số lượt `k` | Chuỗi gồm số lượt, tài xế ưu tiên đầu tiên và tối đa hai tài xế tiếp theo | List rỗng: `Chưa có tài xế nào trong hàng.`; một tài xế: phần sau `tiếp theo:` để trống |

## 2. Giải pháp 1: cắt và ghép list

Ý tưởng: chuẩn hóa `k` bằng modulo, cắt list tại vị trí bắt đầu mới rồi nối phần sau với phần trước. Phép cắt tạo list mới, nên list chấm công ban đầu không thay đổi.

Minh họa với `[An, Bình, Chi, Dũng, Em]`, `k = 2`: phần sau là `[Chi, Dũng, Em]`, phần trước là `[An, Bình]`; nối lại được `[Chi, Dũng, Em, An, Bình]`.

Mã giả:

```text
nếu drivers rỗng: trả list rỗng
shift = k modulo n
trả drivers[shift:] nối drivers[:shift]
```

Thời gian O(n), bộ nhớ phụ O(n). Trong mô hình đếm tham chiếu, hai lát cắt sao chép tổng cộng n tham chiếu; phép nối tạo kết quả và sao chép thêm n tham chiếu, tổng khoảng 2n lần ghi tham chiếu.

## 3. Giải pháp 2: tạo list bằng chỉ số vòng

Ý tưởng: cũng chuẩn hóa `k`, sau đó duyệt đúng `n` vị trí kết quả. Vị trí thứ `i` lấy phần tử tại `(shift + i) % n`; phép modulo đưa chỉ số quay về đầu list khi vượt cuối.

Minh họa với `[An, Bình, Chi, Dũng, Em]`, `k = 2`: các chỉ số nguồn lần lượt là `2, 3, 4, 0, 1`, do đó kết quả là `[Chi, Dũng, Em, An, Bình]`.

Mã giả:

```text
nếu drivers rỗng: trả list rỗng
shift = k modulo n
kết quả = list mới
với i từ 0 đến n - 1:
    thêm drivers[(shift + i) modulo n] vào kết quả
trả kết quả
```

Thời gian O(n), bộ nhớ phụ O(n). Biến đếm số lần ghi tham chiếu vào list kết quả là n; ngoài ra có n phép tính chỉ số vòng.

## 4. Đo thời gian và số thao tác

Đo bằng `timeit.repeat`, mỗi lần chạy xoay list có `k = n - 1`; lấy thời gian nhỏ nhất trong 5 lượt, mỗi lượt gọi hàm 20 lần, rồi chia cho 20. Số thao tác tham chiếu là số lần ghi tham chiếu theo mô hình của từng giải pháp: v1 khoảng 2n (hai lát cắt và phép nối), v2 n (list kết quả). Đây là số đếm theo cấu trúc thuật toán, không phải bộ đếm chèn vào hàm trong lúc đo.

| Kích thước n | Giải pháp 1 (giây/lần) | Giải pháp 2 (giây/lần) | Tham chiếu ghi GP1 | Tham chiếu ghi GP2 |
|---:|---:|---:|---:|---:|
| 10.000 | 0.000032 | 0.000537 | 20.000 | 10.000 |
| 20.000 | 0.000191 | 0.001170 | 40.000 | 20.000 |
| 40.000 | 0.000631 | 0.002423 | 80.000 | 40.000 |

Môi trường đo: Python 3.12.4, Windows 11 x64, AMD64 Family 25 Model 68. Thời gian phụ thuộc máy và tải hệ thống; bảng là số đo tại máy này, không phải cam kết thời gian cố định.

## 5. So sánh và lựa chọn

| Tiêu chí | Giải pháp 1: cắt và ghép | Giải pháp 2: chỉ số modulo |
|---|---|---|
| Thời gian (Big-O) | O(n) | O(n) |
| Bộ nhớ phụ (Big-O) | O(n) cho các lát cắt và list kết quả | O(n) cho list kết quả |
| Kết quả đo | Nhanh hơn ở cả ba kích thước đã đo; 0.000631 giây tại n = 40.000 | 0.002423 giây tại n = 40.000 |
| Dễ đọc, dễ bảo trì | Ngắn, diễn đạt trực tiếp việc tách tại điểm xoay rồi nối | Công thức chỉ số rõ ràng nhưng cần hiểu modulo và tạo từng vị trí |
| Phù hợp với bối cảnh | Rất phù hợp: list được trả mới, cài đặt ngắn và đạt yêu cầu 100.000 tài xế | Đúng và tổng quát, hữu ích khi muốn kiểm soát rõ thứ tự lấy từng phần tử |

`next_round_message` dùng giải pháp 1. Hai cách đều O(n), nhưng cắt ghép ngắn gọn và số đo trên máy thử nhanh hơn; với 100.000 tài xế, cách này vẫn chỉ cần một lượt xử lý tuyến tính, thay vì lặp xoay từng lượt với thao tác dịch list.

## 6. Chạy tay với 5 tài xế và k = 7

Với cả hai cách, `7 % 5 = 2`, nên kết quả tương đương xoay trái hai vị trí.

| Bước | Giải pháp 1: cắt và ghép | Giải pháp 2: chỉ số modulo |
|---|---|---|
| Ban đầu | `[An, Bình, Chi, Dũng, Em]` | `[An, Bình, Chi, Dũng, Em]` |
| Chuẩn hóa | `shift = 7 % 5 = 2` | `shift = 7 % 5 = 2` |
| Tạo phần đầu kết quả | Lát sau: `[Chi, Dũng, Em]` | `i=0`: nguồn `(2+0)%5=2`, lấy Chi |
| Tạo phần tiếp | Lát trước: `[An, Bình]` | `i=1..4`: chỉ số nguồn `3,4,0,1`, lấy Dũng, Em, An, Bình |
| Kết quả | `[Chi, Dũng, Em, An, Bình]` | `[Chi, Dũng, Em, An, Bình]` |

Số tham chiếu được ghi theo mô hình thuật toán: giải pháp 1 khoảng 10 lần (5 để tạo hai lát cắt và 5 để tạo list khi nối); giải pháp 2 là 5 lần ghi vào list kết quả. Không có thao tác dịch phần tử lặp lại theo từng lượt.

## 7. Kiểm tra

Đã chạy `python xoay_vong.py`: đầu ra khớp kịch bản trong README, bao gồm hàng rỗng, `k` âm, `k` lớn hơn số tài xế và 100.000 tài xế; danh sách gốc vẫn bắt đầu bằng `TX0`. Đã chạy `pytest -q`: 6 test passed.
