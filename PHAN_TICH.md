# Phân tích và thiết kế: ngày kỷ lục lượng sạc VinFast

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem | Chọn 1 | Dòng lượng sạc và `Có <n> ngày` | Danh sách rỗng -> 0 ngày |
| 2. Chọn giải pháp | Chuỗi 1/2 | `Đang dùng giải pháp <n>` | Giá trị khác 1,2 -> lỗi |
| 3. Tìm kỷ lục | Chọn 3 | `Có <n> ngày kỷ lục: ngày ...` | Rỗng -> `không có` |
| 4. Thêm ngày | Số nguyên 0..100000 | `Đã thêm ngày <k>: <v> kWh` | Ngoài phạm vi/ký tự -> lỗi |
| 5. Đối chiếu | Hạt giống; số bộ | Khớp hoặc số bộ lệch và bộ lệch đầu | Sai tham số -> lỗi tương ứng |
| 6. Đo | Chọn 6 | Ba dòng n 500/1000/2000 |  |
| 7. Thoát | Chọn 7 | `Tạm biệt!` |  |

## 2. Luồng chương trình

Lặp menu, bắt đầu giải pháp 2. Chọn 2 đổi hàm; chọn 3 dùng hàm đang chọn; thêm kiểm tra qua `parse_number`; đối chiếu dùng `random.Random(seed)` độc lập; thoát 7.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

Giải pháp 1: với mỗi phần tử `k`, duyệt tất cả `j < k`; nếu tất cả `energy[j] < energy[k]` thì ghi ngày `k+1`.

Giải pháp 2: duyệt một lượt; `best = None`; phần tử đầu là kỷ lục; phần tử sau là kỷ lục nếu `value > best`, bằng nhau không đạt, sau đó cập nhật `best` nếu vượt.

## 4. Chạy tay giải pháp 2 trên dữ liệu mẫu

| Ngày | Lượng sạc | Lớn nhất đã gặp (trước ngày này) | Kỷ lục? |
|---|---|---|---|
| 1 | 420 | chưa có | Có |
| 2 | 380 | 420 | Không |
| 3 | 510 | 420 | Có |
| 4 | 510 | 510 | Không |
| 5 | 470 | 510 | Không |
| 6 | 640 | 510 | Có |
| 7 | 300 | 640 | Không |
| 8 | 640 | 640 | Không |
| 9 | 655 | 640 | Có |
| 10 | 120 | 655 | Không |

## 5. Đối chiếu theo hạt giống

| Hạt giống | Số bộ | Kết quả |
|---|---|---|
| 7 | 300 | Khớp cả 300 |

## 6. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | O(n²) | O(n) |
| Bộ nhớ | O(k) kết quả | O(k) kết quả |
| Dễ đọc | Theo đúng định nghĩa từng cặp | Ngắn, cần nhớ lớn nhất |
| Dễ bảo trì | Logic lồng vòng dễ sửa | Logic một vòng rõ ràng |
| Phù hợp | Dữ liệu rất nhỏ | Hàng trăm nghìn ngày |

Python 3.12.10; máy đo tự chạy:

| n | Giải pháp 1 ms | Giải pháp 2 ms |
|---:|---:|---:|
| 500 | 2.798 | 0.028 |
| 1000 | 13.184 | 0.058 |
| 2000 | 52.137 | 0.124 |

Khi n gấp đôi, giải pháp 1 tăng gần 4 lần và giải pháp 2 tăng gần 2 lần. Chọn giải pháp 2 cho dữ liệu lớn.

## 7. Lựa chọn
