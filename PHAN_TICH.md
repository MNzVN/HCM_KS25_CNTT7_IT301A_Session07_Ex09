# Phân tích và thiết kế: hàng chờ phát nhạc Zing MP3

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title)` | `code` (`str`), `title` (`str`). | Chuẩn hóa `code` (cắt khoảng trắng, viết hoa) và `title` (cắt khoảng trắng); nối vào `tail` trong $O(1)$, tăng `size` và trả về `"Đã thêm: <MÃ> - <TÊN>"`. | - **Bẫy 1 (thừa khoảng trắng, chữ thường):** `" zm002 "`, `" Mưa đêm "` chuẩn hóa thành `"Đã thêm: ZM002 - Mưa đêm"`.<br>- **Bẫy 2 (mã đã tồn tại trong hàng chờ):** không thêm, giữ nguyên `size` và trả về `"Bài <MÃ> đã có trong hàng chờ."`. |
| `play_next()` | Không có tham số. | Lấy node ở `head` ra trong $O(1)$, dời `head = head.next`, giảm `size` và trả về `"Đang phát: <MÃ> - <TÊN>"`. | - **Bẫy 3 (hàng chờ rỗng):** trả về `"Hàng chờ đang trống, không có bài để phát."`.<br>- **Bẫy 3 (phát bài cuối cùng):** sau khi dời `head` thành `None`, đặt đồng thời `tail = None` và `size = 0`. |
| `remove_song(code)` | `code` (`str`). | Chuẩn hóa `code`, tìm và gỡ node khỏi danh sách liên kết, giảm `size` và trả về `"Đã bỏ: <MÃ> - <TÊN>"`. | - **Bẫy 4 (không tìm thấy mã bài):** giữ nguyên hàng chờ và trả về `"Không tìm thấy bài <MÃ> trong hàng chờ."`.<br>- **Bẫy 5 (xóa bài ở cuối `tail`):** cập nhật `tail = prev_node` (lùi về node đứng liền trước) để lần `add_song` sau nối đúng vào cuối hàng. |
| `to_lines()` | Không có tham số. | Trả về `list[str]` đánh số từ `1` theo thứ tự phát: `["1. <MÃ> - <TÊN>", ...]`. | - **Hàng chờ rỗng (`head is None`):** trả về `["Hàng chờ đang trống."]`. |

## 2. Giải pháp cho remove_song

* **Các node cần theo dõi khi duyệt:** Vì là danh sách liên kết đơn (mỗi node chỉ biết node đứng sau qua `.next`), khi duyệt từ `head` ta phải giữ đồng thời **hai con trỏ**:
  * `current`: node đang xét ở bước hiện tại.
  * `prev_node`: node đứng ngay trước `current` (khởi tạo bằng `None`).
* **Khi nào phải sửa `head` và `tail`:**
  * **Sửa `head`:** khi node cần xóa nằm ngay đầu hàng chờ (`prev_node is None`, tức `target_node is self.head`), ta chuyển `self.head = target_node.next`.
  * **Sửa `tail`:** khi node cần xóa nằm ở cuối hàng chờ (`target_node is self.tail`), ta lùi `self.tail = prev_node` (nếu hàng chỉ có 1 bài thì `prev_node` là `None`, cả `head` và `tail` đều thành `None`).

**Hình vẽ ba trường hợp (bỏ bài đầu, bỏ bài giữa, bỏ bài cuối) và các liên kết phải sửa:**

1. **Trường hợp 1 — Bỏ bài đầu (`ZM001`, `prev_node = None`):**

       Trước: head -> [ZM001] -> [ZM002] -> [ZM003] (tail) -> None
       Sửa  : head chuyển sang target_node.next ([ZM002])
       Sau  : head -> [ZM002] -> [ZM003] (tail) -> None

2. **Trường hợp 2 — Bỏ bài giữa (`ZM002`, `prev_node = [ZM001]`):**

       Trước: head -> [ZM001] -> [ZM002] -> [ZM003] (tail) -> None
       Sửa  : prev_node.next ([ZM001].next) nối thẳng sang target_node.next ([ZM003])
       Sau  : head -> [ZM001] ------------> [ZM003] (tail) -> None

3. **Trường hợp 3 — Bỏ bài cuối (`ZM003`, `prev_node = [ZM002]`, `target_node is tail`):**

       Trước: head -> [ZM001] -> [ZM002] -> [ZM003] (tail) -> None
       Sửa  : (1) prev_node.next ([ZM002].next) = None
              (2) tail lùi về prev_node ([ZM002])
       Sau  : head -> [ZM001] -> [ZM002] (tail) -> None

## 3. Mã giả

### add_song

    HÀM add_song(code, title):
        clean_code <- code.strip().upper()
        clean_title <- title.strip()
        Duyệt từ head để kiểm tra clean_code đã tồn tại chưa:
            NẾU đã tồn tại:
                TRẢ VỀ "Bài " + clean_code + " đã có trong hàng chờ."
        song_label <- clean_code + " - " + clean_title
        new_node <- Node(song_label)
        NẾU tail là None:
            head <- new_node
            tail <- new_node
        NGƯỢC LẠI:
            tail.next <- new_node
            tail <- new_node
        size <- size + 1
        TRẢ VỀ "Đã thêm: " + song_label

### remove_song

    HÀM remove_song(code):
        clean_code <- code.strip().upper()
        prev_node <- None
        current <- head
        TRONG KHI current khác None:
            NẾU current bắt đầu bằng (clean_code + " - "):
                THOÁT VÒNG LẶP
            prev_node <- current
            current <- current.next
        NẾU current là None:
            TRẢ VỀ "Không tìm thấy bài " + clean_code + " trong hàng chờ."
        NẾU prev_node là None:
            head <- current.next
        NGƯỢC LẠI:
            prev_node.next <- current.next
        NẾU current là tail:
            tail <- prev_node
        size <- size - 1
        TRẢ VỀ "Đã bỏ: " + current.value

## 4. Big-O thời gian (n là số bài đang chờ)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | **$O(n)$** *(thao tác nối vào `tail` là **$O(1)$**)* | Thao tác chèn node mới vào cuối qua con trỏ `tail` chỉ tốn 2 phép gán $O(1)$, nhưng để xử lý Bẫy 2 (kiểm tra trùng mã bài) cần duyệt tối đa $n$ node trong danh sách. |
| `play_next` | **$O(1)$** | Chỉ lấy giá trị ở `head` và cập nhật `head = head.next` (cùng kiểm tra `tail` nếu rỗng), không phụ thuộc vào độ dài $n$ của hàng chờ. |
| `remove_song` | **$O(n)$** | Phải duyệt tuần tự từ `head` theo `.next` để tìm node có mã khớp (trường hợp xấu nhất bài nằm ở cuối hoặc không có trong hàng phải đi qua đủ $n$ node); việc đổi liên kết sau khi tìm thấy tốn $O(1)$. |
| `to_lines` | **$O(n)$** | Đi qua đúng $n$ node từ `head` đến `None` một lần để định dạng và thêm từng chuỗi vào danh sách kết quả. |