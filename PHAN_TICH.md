# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem k thông báo mới nhất | Chuỗi k (phải là số nguyên dương) | In lần lượt `1.`, `2.`, ... k thông báo mới nhất từ head; k > size thì in tất cả; bảng rỗng thì không in dòng nào | `Lỗi: Số thông báo phải là số nguyên dương` |
| 2. Thêm thông báo | Chuỗi nội dung (sau khi bỏ khoảng trắng hai đầu phải dài 1..60 ký tự) | `Đã thêm. Có <size> thông báo.` (size mới) | `Lỗi: Thông báo phải có từ 1 đến 60 ký tự` |
| 3. Xem thông báo thứ i | Chuỗi i (phải là số nguyên, 1 <= i <= size; thứ 1 là mới nhất = head) | In đúng nội dung thông báo thứ i | `Lỗi: Thứ tự phải từ 1 đến <size>` (size hiện tại) |
| 4a. Đo thêm vào đầu | Chọn phép đo 1 | Bảng `n | list (ms) | danh sách liên kết (ms)` với n = 10000, 20000, 40000 | `Lựa chọn không hợp lệ.` |
| 4b. Đo đọc vị trí | Chọn phép đo 2 | Bảng kết quả với n = 2000, 4000, 8000 (200 vị trí rải đều) | `Lựa chọn không hợp lệ.` |
| Menu chính | Chuỗi lựa chọn 1-5 | Chạy đúng chức năng; chọn 5 in `Cảm ơn bạn đã mua sắm trên Tiki!` và dừng | Nhập chữ: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; nhập số ngoài 1-5: `Lựa chọn không hợp lệ.` |

**Bẫy riêng:**
- Thứ tự đếm từ 1: thông báo thứ 1 là `head`, thứ `size` là cũ nhất (get dùng chỉ số từ 0 nên lấy `get(i-1)`).
- k lớn hơn size: duyệt đến khi hết danh sách (node = None) nên tự động in tất cả; bảng rỗng trả list rỗng `[]`.
- Số đo đúng cách: dữ liệu mẫu cho phép đọc theo vị trí (list, các vị trí rải đều) được dựng **trước** khi tính giờ; chỉ `timeit` phần thao tác cần so sánh.

## 2. Luồng chương trình

```
main():
    feed = make_feed()          # bảng mẫu 5 thông báo
    in menu chính
    lặp:
        đọc lựa chọn
        1: đọc k -> latest(feed, k) -> in đánh số từ 1
        2: đọc nội dung -> push(feed, text) -> in "Đã thêm. Có size thông báo."
        3: đọc i -> notice_at(feed, i) -> in thông báo
        4: menu phụ -> bench_front hoặc bench_index -> in bảng kết quả
        5: in lời cảm ơn -> thoát
        sai: in thông báo lỗi -> in lại menu chính
```

Mọi lỗi dữ liệu được bắt bằng `try/except ValueError` và in `Lỗi: <thông báo>`, chương trình không dừng.

Luồng nghiệp vụ (tóm tắt hàm):
- `NoticeFeed.add_first(value)`: tạo Node mới với next = head, gán head = node, tăng size. O(1), không duyệt.
- `NoticeFeed.get(index)`: kiểm tra 0 <= index < size, rồi đi index bước từ head.
- `push(feed, text)`: strip, kiểm tra 1..60 ký tự, gọi add_first, trả về nội dung.
- `latest(feed, k_text)`: parse k (>= 1), duyệt từ head tối đa k node gom vào list kết quả.
- `notice_at(feed, i_text)`: parse i trong 1..size, trả `feed.get(i - 1)`.

## 3. Big-O

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Thêm vào đầu | O(n) | O(1) | `insert(0, ...)` phải dời tất cả n phần tử cũ sang phải một ô; danh sách liên kết chỉ tạo node mới, nối next = head và đổi head, không đi qua node nào. |
| Đọc vị trí i | O(1) | O(i) | `items[i]` nhảy thẳng tới ô thứ i của mảng liên tiếp; danh sách liên kết phải đi qua i-1 node bằng `next`. |

## 4. Số đo trên máy bạn

Phiên bản Python, máy đo: Python 3.14.5, Windows x64 (Intel Core i5-10400).

| Phép đo | n | list (ms) | Danh sách liên kết (ms) |
|---|---|---|---|
| Thêm vào đầu | 10000 | 30.48 | 5.75 |
| Thêm vào đầu | 20000 | 153.94 | 18.45 |
| Thêm vào đầu | 40000 | 662.93 | 25.41 |
| Đọc vị trí (200 vị trí) | 2000 | 0.03 | 18.61 |
| Đọc vị trí (200 vị trí) | 4000 | 0.03 | 29.77 |
| Đọc vị trí (200 vị trí) | 8000 | 0.04 | 68.42 |

**Nhận xét:**
- Thêm vào đầu: n gấp đôi thì list tăng hơn gấp đôi (30.48 -> 153.94 -> 662.93, tức x5 rồi x4.3) — đúng dáng O(n), thực tế còn tốn thêm chi phí cấp phát/dời nên tăng nhanh hơn tuyến tính. Danh sách liên kết cũng tăng gần tuyến tính theo n (vì phải dựng n node, mỗi node là O(1)) nhưng luôn nhỏ hơn list ~4-25 lần.
- Đọc vị trí: list gần như không đổi (0.03 -> 0.04 ms) khi n gấp đôi gấp ba lần — đúng O(1). Danh sách liên kết tăng x1.6 rồi x2.3 khi n gấp đôi — đúng O(n).

## 5. Kết luận

- **Màn hình "thêm thông báo" (mới nhất lên đầu)** nên dùng **danh sách liên kết**: số đo cho thấy nhanh hơn list từ 5 đến 25 lần với n = 10000..40000, và tốc độ chênh lệch tăng dần khi n lớn. Người dùng mua nhiều sẽ có hàng chục nghìn thông báo, mỗi lần thêm một thông báo là một thao tác rất thường xuyên.
- **Màn hình "xem thông báo thứ i"** nên dùng **list**: đọc theo vị trí nhanh hơn hẳn (0.03 ms so với 18-68 ms) vì truy cập ngẫu nhiên O(1). Đây đúng là lo lắng của kỹ sư thứ hai trong đề.
- **Kết luận cho Tiki:** nếu cả hai màn hình đều quan trọng, có thể lưu list làm dữ liệu chính (để xem theo vị trí) và tham chiếu head danh sách liên kết làm "bộ đệm" cho việc thêm mới; hoặc dùng danh sách liên kết cho bảng thông báo (thao tác thêm chiếm đa số) và chấp nhận chậm khi tra theo thứ tự vì chức năng đó ít dùng hơn.
