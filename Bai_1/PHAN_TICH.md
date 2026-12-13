# Phân tích và thiết kế: kiểm tra thẻ định dạng

## 1. Input / Output

| Hàm                    | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ           | Trả về trong các bẫy                                                                 |
| ---------------------- | ---------------------- | --------------------------- | ------------------------------------------------------------------------------------ |
| `find_tags(text)`      | Chuỗi mô tả sản phẩm   | List các bộ `(vị trí, thẻ)` | Bỏ qua dấu `<` không tạo thành thẻ hợp lệ                                            |
| `check_tags(text)`     | Chuỗi mô tả sản phẩm   | `None`                      | Chuỗi thông báo lỗi đầu tiên khi thẻ đóng sai, không có thẻ mở hoặc thẻ mở chưa đóng |
| `review_message(text)` | Chuỗi mô tả sản phẩm   | `Hợp lệ (n thẻ).`           | `Từ chối: <dòng lỗi>`                                                                |

Các trường hợp đặc biệt:

- Thẻ tự đóng như `<br/>` được tính vào tổng số thẻ nhưng không đưa vào Stack.
- Thẻ mở và đóng không phân biệt chữ hoa, chữ thường.
- Nếu có nhiều thẻ chưa đóng, thông báo lỗi thẻ mở sau cùng.
- Dấu `<` không tạo thành thẻ hợp lệ không được xem là thẻ.

## 2. Ngăn xếp lưu gì; chạy tay

Ngăn xếp lưu hai thông tin cho mỗi thẻ mở:

- Tên thẻ đã chuẩn hóa thành chữ thường.
- Vị trí của dấu `<` trong mô tả.

Ví dụ: `("<i>", 8)` biểu thị thẻ `<i>` xuất hiện tại vị trí 8.

### Chạy tay với mô tả `<b>Giảm <i>50%</b></i>`

| Thẻ được xử lý       | Thao tác                            | Ngăn xếp sau thẻ           |
| -------------------- | ----------------------------------- | -------------------------- |
| `<b>` tại vị trí 0   | Đẩy vào Stack                       | `[("<b>", 0)]`             |
| `<i>` tại vị trí 8   | Đẩy vào Stack                       | `[("<b>", 0), ("<i>", 8)]` |
| `</b>` tại vị trí 14 | Kiểm tra với đỉnh Stack, không khớp | `[("<b>", 0), ("<i>", 8)]` |

Kết quả:

```text
Thẻ </b> ở vị trí 14 không khớp với <i> ở vị trí 8
```

Thuật toán dừng ngay tại lỗi đầu tiên, không cần kiểm tra các thẻ tiếp theo.

## 3. Ba kiểu sai và ba thông báo

| Kiểu sai                 | Điều kiện phát hiện                     | Thông báo                                            |
| ------------------------ | --------------------------------------- | ---------------------------------------------------- |
| Thẻ đóng không khớp      | Tên thẻ đóng khác tên ở đỉnh Stack      | `Thẻ </b> ở vị trí 14 không khớp với <i> ở vị trí 8` |
| Thẻ đóng không có thẻ mở | Stack rỗng khi gặp thẻ đóng             | `Thẻ </u> ở vị trí 12 không có thẻ mở`               |
| Thẻ mở chưa đóng         | Stack vẫn còn phần tử sau khi duyệt hết | `Thẻ <i> ở vị trí 8 chưa đóng`                       |

## 4. Thẻ chưa đóng: báo thẻ nào

Khi duyệt hết mô tả mà Stack vẫn còn phần tử, cần báo thẻ ở đỉnh Stack.

Lý do:

- Thẻ ở đỉnh Stack là thẻ mở xuất hiện sau cùng nhưng chưa được đóng.
- Theo nguyên tắc LIFO, thẻ mở sau cùng phải được đóng trước.
- Nếu còn nhiều thẻ mở, thẻ ở đỉnh Stack là thẻ cần được xử lý trước.

Ví dụ:

```text
<b>Hàng <i>mới
```

Stack sau khi duyệt:

```text
[("<b>", 0), ("<i>", 8)]
```

Thông báo:

```text
Thẻ <i> ở vị trí 8 chưa đóng
```

### Vì sao chỉ đếm số thẻ mở và đóng là sai?

Ví dụ:

```text
<b><i></b></i>
```

Số lượng thẻ mở và đóng của từng loại đều bằng nhau:

- Thẻ b: 1 mở, 1 đóng.
- Thẻ i: 1 mở, 1 đóng.

Tuy nhiên, thứ tự lồng sai vì `</b>` xuất hiện trước `</i>`, trong khi `<i>` đang nằm trên đỉnh Stack.

Vì vậy, chỉ đếm số lượng thẻ không thể kiểm tra chính xác thứ tự lồng nhau.

## 5. Nếu cho phép thuộc tính trong thẻ

Ví dụ:

```html
<a href="https://example.com">Liên kết</a>
```

Phần cần thay đổi:

- Hàm `find_tags()` phải được mở rộng để nhận diện tên thẻ có thuộc tính.
- Cần tách tên thẻ khỏi phần thuộc tính, không xem toàn bộ nội dung bên trong dấu ngoặc nhọn là tên thẻ.

Phần giữ nguyên:

- Ngăn xếp vẫn lưu tên thẻ và vị trí.
- Khi gặp thẻ mở, đưa tên thẻ vào Stack.
- Khi gặp thẻ đóng, so sánh với tên thẻ ở đỉnh Stack.
- Khi kết thúc, kiểm tra Stack có rỗng hay không.

## 6. Bộ dữ liệu thử

| Mô tả                               | Kết quả mong đợi                                                   | Kết quả chạy thật |
| ----------------------------------- | ------------------------------------------------------------------ | ----------------- |
| `<b>Tai nghe</b><br/>`              | Hợp lệ (3 thẻ).                                                    | Điền sau khi chạy |
| `<b>Giảm <i>50%</b></i>`            | Từ chối: Thẻ `</b>` ở vị trí 14 không khớp với `<i>` ở vị trí 8    | Điền sau khi chạy |
| `Giá < 100k, </u>bảo hành`          | Từ chối: Thẻ `</u>` ở vị trí 12 không có thẻ mở                    | Điền sau khi chạy |
| `<B>Hàng chính hãng</b>`            | Hợp lệ (2 thẻ).                                                    | Điền sau khi chạy |
| `<ul><li>Màu đen<li>Màu trắng</ul>` | Từ chối: Thẻ `</ul>` ở vị trí 28 không khớp với `<li>` ở vị trí 15 | Điền sau khi chạy |
| `Không có thẻ nào`                  | Hợp lệ (0 thẻ).                                                    | Điền sau khi chạy |
| `<b>Hàng <i>mới`                    | Từ chối: Thẻ `<i>` ở vị trí 8 chưa đóng                            | Điền sau khi chạy |

## 7. Độ phức tạp

Gọi:

- n là độ dài chuỗi mô tả.
- t là số thẻ được tìm thấy trong mô tả.

### Hàm find_tags

- Thời gian: O(n) trong trường hợp thông thường của việc duyệt chuỗi và tìm dấu `>`.
- Bộ nhớ phụ: O(t) để lưu danh sách các thẻ tìm được.

### Hàm check_tags

- Duyệt danh sách thẻ đúng một lần.
- Mỗi thẻ chỉ được đẩy vào hoặc lấy ra khỏi Stack tối đa một lần.
- Thao tác trên Stack có độ phức tạp O(1).

Do đó:

- Thời gian xử lý Stack: O(t).
- Bộ nhớ phụ của Stack: O(t).
- Nếu tính cả quá trình `find_tags` và danh sách kết quả: O(n + t) thời gian và O(t) bộ nhớ phụ.

### Hàm review_message

- Gọi `check_tags()` để kiểm tra.
- Đếm số thẻ bằng kết quả `find_tags()`.
- Độ phức tạp thời gian tổng thể: O(n).
- Bộ nhớ phụ: O(t).

## 8. Kết luận

Ngăn xếp phù hợp để kiểm tra tính hợp lệ của các thẻ định dạng vì có nguyên tắc LIFO. Thẻ mở sau cùng phải được đóng trước, nhờ đó có thể phát hiện chính xác lỗi lồng thẻ sai thứ tự.

Giải pháp sử dụng Stack kết hợp với vòng lặp giúp xử lý được mô tả dài và nhiều cấp lồng nhau mà không cần đệ quy. Đồng thời, việc lưu tên thẻ và vị trí giúp tạo thông báo lỗi cụ thể, hỗ trợ người bán sửa mô tả sản phẩm.
