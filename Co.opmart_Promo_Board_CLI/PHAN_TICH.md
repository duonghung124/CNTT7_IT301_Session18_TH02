# PHÂN TÍCH — Co.opmart Promo Board CLI

## 1. Dữ liệu và quy tắc
Mỗi phần tử là `(tên, giá)`. Danh sách gốc giữ thứ tự ngành hàng gửi lên. Tên được so sánh sau `strip().casefold()`; giá là số nguyên từ 1.000 đến 5.000.000 đồng. Khóa sắp xếp là `(giá, tên chuẩn hóa)`. Sắp xếp tạo list mới, không sửa list gốc.

## 2. Input / Output
- **1. Xem bảng giá:** không cần input; in toàn bộ sản phẩm theo giá tăng dần, cùng giá theo tên. Bảng gốc không đổi.
- **2. Thêm:** input tên và giá; hợp lệ thì thêm cuối danh sách và in `Đã thêm <tên>`. Tên rỗng báo `Tên sản phẩm không được để trống`; tên trùng báo `Sản phẩm đã có: <tên>`; giá sai báo `Giá phải là số nguyên từ 1000 đến 5000000`. Dữ liệu sai không được thêm.
- **3. Đổi giá:** input tên và giá mới; hợp lệ in `Đã đổi giá <tên>: <cũ> -> <mới>`. Không tìm thấy báo `Không có sản phẩm <tên>`. Giá sai không làm thay đổi giá cũ.
- **4. K rẻ nhất:** input k; in k sản phẩm đã sắp xếp. k không phải số nguyên hoặc ngoài [1,n] báo `Số sản phẩm phải từ 1 đến <n>`.
- **5. Thoát:** in số sản phẩm hiện có rồi kết thúc.
- Menu ngoài 1–5 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và tiếp tục.

## 3. Luồng chương trình
Khởi tạo dữ liệu mẫu → lặp in menu/đọc lựa chọn → gọi chức năng tương ứng → bắt `ValueError` và in `Lỗi: ...` → quay lại menu. Chỉ lựa chọn 5 kết thúc chương trình.

## 4. Merge sort
- **B1 cơ sở:** `len(items) <= 1`, trả `items[:]` để luôn có list mới.
- **B2 chia:** lấy `middle = len(items) // 2`, tạo hai lát trái/phải.
- **B3:** đệ quy sắp xếp nửa trái.
- **B4:** đệ quy sắp xếp nửa phải.
- **B5 trộn:** dùng hai chỉ số, lấy phần tử có khóa `(giá, tên chuẩn hóa)` nhỏ hơn; nối phần còn dư.

### Cây chia và các lần trộn (ST=32k, G=165k, NM=39k, D=52k, M=105k, BQ=39k)
```text
                    [ST,G,NM,D,M,BQ]
                    /             \
                [ST,G,NM]       [D,M,BQ]
                 /    \          /    \
               [ST] [G,NM]     [D]  [M,BQ]
                    /  \             /  \
                  [G] [NM]          [M] [BQ]

Trộn đáy: [G]+[NM] -> [NM,G]; [M]+[BQ] -> [BQ,M]
Trộn giữa: [ST]+[NM,G] -> [ST,NM,G]
            [D]+[BQ,M] -> [BQ,D,M]
Trộn cuối: [ST,NM,G]+[BQ,D,M]
         -> [ST,BQ,NM,D,M,G]
```
Bánh quy đứng trước Nước mắm 500ml khi cùng giá vì tên là tiêu chí phụ. Thứ tự list gốc vẫn `[ST,G,NM,D,M,BQ]`.

## 5. Ba câu hỏi đệ quy (Session 17)
1. **Điều kiện dừng?** `len(items) <= 1`; list rỗng và list một phần tử đã có thứ tự.
2. **Mỗi lời gọi có tiến gần điều kiện dừng?** Có; với n>1, hai nửa đều nhỏ hơn n, cuối cùng đạt 0 hoặc 1.
3. **Kết quả lời gọi con dùng thế nào?** Hai nửa đã sắp xếp được trộn theo khóa giá/tên thành list mới trả về cho lời gọi cha.

Nếu chỉ dùng `len(items) == 1`, list rỗng không dừng; chia rỗng thành hai list rỗng và gọi đệ quy mãi, gây `RecursionError`. Vì vậy cần `<= 1`.

## 6. Độ phức tạp
Merge sort có thời gian tốt/trung bình/xấu đều **O(n log n)**: log n tầng, mỗi tầng trộn O(n). Bộ nhớ phụ **O(n)** cho các lát cắt và list trộn, cùng O(log n) ngăn xếp đệ quy. Selection sort cần O(n²) so sánh; với 50.000 phần tử khoảng 1,25 tỷ phép so sánh. Merge sort chỉ tăng theo n log n (xấp xỉ 780 nghìn đơn vị n log₂n), nên phù hợp danh sách lớn.

## 7. Chạy
```bash
python main.py
python kiem_tra.py
```
