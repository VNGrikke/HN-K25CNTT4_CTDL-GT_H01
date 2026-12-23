"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng đơn giặt chờ giặt của tiệm CleanPro.

Đơn giặt đến trước được giặt trước. Mỗi phần tử trong hàng là mã đơn giặt (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def peek(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        new_node = Node(value)
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1  # Đã sửa từ self.size

    def dequeue(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        data = self.head.value
        self.head = self.head.next

        if self.head is None:
            self.tail = None
        self._size -= 1  # Đã sửa từ self.size
        return data

    def size(self):
        return self._size  # Đã sửa từ self.size

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Đơn giặt có mã đơn giặt value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        # 1. Hàng rỗng
        if self.is_empty():
            return False

        # 2. Đơn giặt cần bỏ nằm ngay ở đầu hàng (head)
        if self.head.value == value:
            self.head = self.head.next
            # Nếu sau khi bỏ mà hàng rỗng (tức là vừa bỏ đơn duy nhất)
            if self.head is None:
                self.tail = None
            self._size -= 1
            return True

        # 3. Đơn giặt nằm ở giữa hoặc cuối hàng
        prev = self.head
        current = self.head.next
        while current is not None:
            if current.value == value:
                # Bỏ qua node current bằng cách nối prev thẳng sang node sau current
                prev.next = current.next
                # Nếu node vừa bỏ là node cuối cùng (tail), lùi tail về prev
                if current == self.tail:
                    self.tail = prev
                self._size -= 1
                return True
            prev = current
            current = current.next

        # 4. Duyệt hết hàng nhưng không tìm thấy
        return False