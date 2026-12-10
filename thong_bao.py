"""Nghiệp vụ bảng thông báo đơn hàng của ứng dụng Tiki.

Thông báo mới nhất đứng đầu. Bảng thông báo là danh sách liên kết đơn có head và size. Không dùng list Python để lưu bảng.
Các hàm đo so sánh với list Python bằng timeit.
"""
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class NoticeFeed:
    """Danh sách liên kết đơn có head và size."""

    def __init__(self):
        self.head = None
        self.size = 0

    def add_first(self, value):
        """Thêm value trước head, tăng size. Không duyệt danh sách."""
        node = Node(value, self.head)
        self.head = node
        self.size = self.size + 1

    def get(self, index):
        """Giá trị ở chỉ số index (0 là head); ngoài 0..size-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or index >= self.size:
            raise IndexError("Chỉ số ngoài phạm vi")
        node = self.head
        position = 0
        while position < index:
            node = node.next
            position = position + 1
        return node.value


def make_feed():
    """Có sẵn. Bảng mẫu: thêm lần lượt 5 thông báo, thông báo thêm sau cùng đứng đầu."""
    feed = NoticeFeed()
    for text in ["TK1001 đã xác nhận", "TK1001 đang giao", "TK1002 đã xác nhận", "TK1001 đã giao", "TK1003 đã xác nhận"]:
        feed.add_first(text)
    return feed


def push(feed, text):
    """Thêm thông báo mới (bỏ khoảng trắng hai đầu, 1 đến 60 ký tự, sai báo ValueError("Thông báo phải có từ 1 đến 60 ký tự")).
    Trả về nội dung đã thêm."""
    text = text.strip()
    if len(text) < 1 or len(text) > 60:
        raise ValueError("Thông báo phải có từ 1 đến 60 ký tự")
    feed.add_first(text)
    return text


def parse_count(text, low, high, message):
    """Có sẵn. Số nguyên trong [low, high], sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or not low <= int(text) <= high:
        raise ValueError(message)
    return int(text)


def latest(feed, k_text):
    """k thông báo mới nhất (k là số nguyên dương; k lớn hơn size thì lấy tất cả) dưới dạng list, duyệt một lần từ head.
    k sai báo ValueError("Số thông báo phải là số nguyên dương")."""
    count = parse_count(k_text, 1, 10 ** 18, "Số thông báo phải là số nguyên dương")
    result = []
    node = feed.head
    taken = 0
    while node is not None and taken < count:
        result.append(node.value)
        node = node.next
        taken = taken + 1
    return result


def notice_at(feed, i_text):
    """Thông báo thứ i (đếm từ 1, mới nhất là 1); ngoài 1..size báo ValueError("Thứ tự phải từ 1 đến <size>")."""
    message = "Thứ tự phải từ 1 đến " + str(feed.size)
    order = parse_count(i_text, 1, feed.size, message)
    return feed.get(order - 1)


def measure_seconds(task, number=1):
    """Đo thời gian chạy task bằng timeit, đổi ra mili giây."""
    return timeit.timeit(task, number=number) * 1000


def add_front_list(count):
    """Thêm count phần tử vào đầu một list bằng insert(0, ...)."""
    items = []
    for i in range(count):
        items.insert(0, i)
    return items


def add_front_feed(count):
    """Thêm count phần tử vào đầu một NoticeFeed bằng add_first."""
    feed = NoticeFeed()
    for i in range(count):
        feed.add_first(i)
    return feed


def bench_front(sizes, number=1):
    """Với từng n: thời gian (ms) thêm n thông báo vào đầu một list rỗng bằng insert(0, ...) và vào một NoticeFeed rỗng.
    Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    rows = []
    for n in sizes:
        task_list = lambda: add_front_list(n)
        task_feed = lambda: add_front_feed(n)
        ms_list = measure_seconds(task_list, number)
        ms_feed = measure_seconds(task_feed, number)
        rows.append((n, ms_list, ms_feed))
    return rows


def bench_index(sizes, probes=200, number=1):
    """Với từng n: dựng list và NoticeFeed n phần tử (không tính giờ), rồi đo (ms) đọc probes vị trí rải đều 0..n-1
    bằng items[i] và bằng feed.get(i). Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    rows = []
    for n in sizes:
        items = add_front_list(n)
        feed = add_front_feed(n)
        # Các vị trí rải đều từ 0 đến n-1, dựng trước ngoài phần tính giờ.
        positions = []
        for i in range(probes):
            positions.append(i * (n - 1) // max(probes - 1, 1))

        def task_list():
            for i in positions:
                items[i]

        def task_feed():
            for i in positions:
                feed.get(i)

        ms_list = measure_seconds(task_list, number)
        ms_feed = measure_seconds(task_feed, number)
        rows.append((n, ms_list, ms_feed))
    return rows
