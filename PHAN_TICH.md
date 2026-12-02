# PHÂN TÍCH – Circle K Cash Book CLI (TH06)

## 1. Dữ liệu và chức năng

Sổ quỹ là danh sách các giao dịch theo thứ tự thời gian. Mỗi giao dịch có dạng `[mã, loại, số tiền]`. Quỹ đầu ca là `OPENING = 2.000.000đ`.

| Chức năng | Input | Output / xử lý |
|---|---|---|
| Xem toàn bộ | Lựa chọn 1 | Duyệt sổ một lần, in số dư sau từng giao dịch |
| Xem gần nhất | Lựa chọn 2 và k | Kiểm tra k nguyên dương, in tối đa k giao dịch mới nhất trước |
| Ghi giao dịch | Loại và số tiền | Chuẩn hóa loại, kiểm tra số tiền và số dư, sinh mã tiếp theo |
| Báo cáo tổng | Lựa chọn 1 | Tổng THU, tổng CHI và số dư cuối |
| Top khoản chi | Lựa chọn 2 | Tối đa 3 khoản CHI lớn nhất; bằng nhau giữ thứ tự sổ |
| Đo hiệu năng | Không có input ngoài | Đo `balance` trên sổ giả lập và kích thước list sổ |
| Thoát | Lựa chọn 5 | In số dư cuối ca và kết thúc |

## 2. Xử lý dữ liệu sai

- Loại giao dịch được bỏ khoảng trắng và đổi chữ in hoa. Chỉ nhận `THU` hoặc `CHI`; sai báo `Loại giao dịch phải là THU hoặc CHI`.
- Số tiền phải là số nguyên dương. Giá trị 0, số âm, số thập phân hoặc chữ đều báo `Số tiền phải là số nguyên dương`.
- Nếu khoản CHI lớn hơn số dư hiện tại, báo `Không đủ tiền trong quỹ: số dư <tiền>`. Chi đúng bằng số dư vẫn được phép.
- Các trường hợp sai không được thêm giao dịch vào sổ.
- k phải là số nguyên dương; sai báo `Số giao dịch phải là số nguyên dương`.
- Menu phụ sai báo `Lựa chọn không hợp lệ.`; menu chính sai báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Tính số dư từng dòng

**Cách 1 – cộng lại từ đầu cho từng dòng:** để tính số dư ở dòng i, cộng/trừ i giao dịch từ đầu sổ. Tổng số phép cập nhật số dư là:

`1 + 2 + ... + n = n(n + 1) / 2`

Do đó thời gian là O(n²). Với 40.000 giao dịch, số lượt cập nhật xấp xỉ 800 triệu.

**Cách 2 – một lượt duyệt:** bắt đầu từ `OPENING`, lần lượt cộng tiền THU hoặc trừ tiền CHI, rồi lưu số dư hiện tại vào kết quả. Mỗi giao dịch được xử lý đúng một lần, nên thời gian O(n), bộ nhớ kết quả O(n).

Với n = 40.000, cách một lượt chỉ xử lý 40.000 giao dịch, phù hợp yêu cầu hoàn thành dưới một giây. Hàm `running_balances` dùng cách này.

## 4. Đo hiệu năng

`benchmark` tạo sổ giả lập bằng `make_big_book(n)`, dùng `timeit` để đo trung bình thời gian một lần gọi `balance`, đổi sang mili giây và lấy `sys.getsizeof(book)`.

Bảng số đo trên môi trường chạy hiện tại (thời gian có thể khác trên máy cá nhân):

| n | tính số dư (ms) | getsizeof list sổ (byte) |
|---:|---:|---:|
| 20.000 | 0.84 | 173.016 |
| 40.000 | 1.59 (x1.9) | 351.064 |
| 80.000 | 3.55 (x2.2) | 711.960 |

Khi n tăng gấp đôi, thời gian tính số dư thường tăng xấp xỉ gấp đôi vì `balance` có độ phức tạp O(n). Kích thước list ngoài cũng tăng gần gấp đôi do list phải chứa số tham chiếu phần tử nhiều hơn.

`sys.getsizeof(book)` chỉ đo kích thước của đối tượng list ngoài, bao gồm vùng chứa các tham chiếu; nó **không cộng kích thước của các list con và các đối tượng chuỗi/số nguyên** nằm bên trong.

## 5. Báo cáo và top khoản chi

`totals` duyệt sổ một lần và cộng riêng tổng THU, tổng CHI. Số dư cuối bằng `OPENING + tổng THU - tổng CHI`.

`top_expenses` lấy các giao dịch CHI rồi sắp xếp giảm dần theo số tiền. Python sort là sắp xếp ổn định, vì vậy các khoản chi có số tiền bằng nhau giữ thứ tự xuất hiện ban đầu. Hàm chỉ tạo danh sách kết quả phụ, không sửa sổ gốc.

## 6. Luồng chương trình

1. Tạo sổ mẫu bằng `make_book()`.
2. Hiển thị menu chính trong vòng lặp.
3. Gọi chức năng theo lựa chọn; phần giao diện nhận input và in kết quả.
4. Hàm nghiệp vụ không gọi `input()` hoặc `print()`, chỉ trả dữ liệu hoặc phát sinh `ValueError`.
5. Menu bắt lỗi và in thông báo để chương trình tiếp tục chạy.
6. Khi chọn 5, in số dư cuối ca và thoát.
