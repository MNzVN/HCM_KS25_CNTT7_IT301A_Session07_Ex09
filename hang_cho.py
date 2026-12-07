"""Hàng chờ phát nhạc: danh sách liên kết đơn, mỗi node giữ một chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PlayQueue:
    def __init__(self):
        self.head = None    # bài sẽ phát tiếp theo
        self.tail = None    # bài cuối hàng chờ
        self.size = 0       # số bài đang chờ

    def _find_node(self, clean_code):
        """Hàm phụ trợ: tìm node có mã bài khớp clean_code; trả về (prev_node, target_node)."""
        prev_node = None
        current = self.head
        prefix = f"{clean_code} - "
        while current is not None:
            if current.value.startswith(prefix):
                return prev_node, current
            prev_node = current
            current = current.next
        return None, None

    def add_song(self, code, title):
        """Thêm một bài vào cuối hàng chờ. Trả về thông báo (xem đề, mục 2.1)."""
        clean_code = code.strip().upper()
        clean_title = title.strip()

        # Kiểm tra trùng mã trong hàng chờ (Bẫy 2)
        _, existing = self._find_node(clean_code)
        if existing is not None:
            return f"Bài {clean_code} đã có trong hàng chờ."

        song_label = f"{clean_code} - {clean_title}"
        new_node = Node(song_label)

        if self.tail is None:
            # Hàng chờ đang rỗng: head và tail cùng trỏ tới node mới
            self.head = new_node
            self.tail = new_node
        else:
            # Nối node mới vào sau tail cũ và cập nhật tail sang node mới -> O(1)
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        return f"Đã thêm: {song_label}"

    def play_next(self):
        """Lấy bài ở đầu hàng chờ ra để phát. Trả về thông báo (xem đề, mục 2.2)."""
        if self.head is None:
            return "Hàng chờ đang trống, không có bài để phát."

        # Lưu thông tin bài ở đầu và dời head sang bài kế tiếp -> O(1)
        song_label = self.head.value
        self.head = self.head.next
        self.size -= 1

        # Nếu vừa phát bài cuối cùng thì đặt tail về None (Bẫy 3)
        if self.head is None:
            self.tail = None

        return f"Đang phát: {song_label}"

    def remove_song(self, code):
        """Bỏ bài có mã code khỏi hàng chờ. Trả về thông báo (xem đề, mục 2.3)."""
        clean_code = code.strip().upper()
        prev_node, target_node = self._find_node(clean_code)

        if target_node is None:
            return f"Không tìm thấy bài {clean_code} trong hàng chờ."

        # Cập nhật liên kết trước target_node (hoặc dời head nếu xóa bài đầu)
        if prev_node is None:
            self.head = target_node.next
        else:
            prev_node.next = target_node.next

        # Nếu bài bị xóa đang là node cuối, lùi tail về prev_node (Bẫy 5)
        if target_node is self.tail:
            self.tail = prev_node

        self.size -= 1
        return f"Đã bỏ: {target_node.value}"

    def to_lines(self):
        """Trả về list các dòng hiển thị hàng chờ (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Hàng chờ đang trống."]

        lines = []
        current = self.head
        index = 1
        while current is not None:
            lines.append(f"{index}. {current.value}")
            current = current.next
            index += 1
        return lines


if __name__ == "__main__":
    queue = PlayQueue()
    print(queue.add_song("ZM001", "Bình minh trên phố"))
    print(queue.add_song("  zm002 ", " Mưa đêm "))
    print(queue.add_song("ZM003", "Đường về nhà"))
    print(queue.add_song("zm001", "Bình minh trên phố"))
    print(queue.remove_song("ZM999"))
    print(queue.remove_song("zm003"))
    print(queue.add_song("ZM004", "Phố cũ"))
    for line in queue.to_lines():
        print(line)
    print("Số bài đang chờ:", queue.size)
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    for line in queue.to_lines():
        print(line)