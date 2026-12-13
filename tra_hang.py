"""Hàng đợi phiếu trả hàng của Tiki."""

from collections import deque


class TwoStackQueue:
    """Hàng đợi FIFO cài bằng hai ngăn xếp (list): _in nhận phiếu mới, _out lấy phiếu cũ nhất."""

    def __init__(self):
        self._in = []
        self._out = []

    def _refill(self):
        """Chỉ đổ từ _in sang _out khi _out đang rỗng để giữ đúng thứ tự FIFO."""
        if not self._out:
            while self._in:
                self._out.append(self._in.pop())

    def enqueue(self, ticket):
        self._in.append(ticket)

    def dequeue(self):
        self._refill()
        if not self._out:
            raise IndexError("hàng đợi rỗng")
        return self._out.pop()

    def peek(self):
        self._refill()
        if not self._out:
            raise IndexError("hàng đợi rỗng")
        return self._out[-1]

    def size(self):
        return len(self._in) + len(self._out)


class DequeQueue:
    """Hàng đợi FIFO cài bằng collections.deque (hai đầu O(1))."""

    def __init__(self):
        self._items = deque()

    def enqueue(self, ticket):
        self._items.append(ticket)

    def dequeue(self):
        if not self._items:
            raise IndexError("hàng đợi rỗng")
        return self._items.popleft()

    def peek(self):
        if not self._items:
            raise IndexError("hàng đợi rỗng")
        return self._items[0]

    def size(self):
        return len(self._items)


if __name__ == "__main__":
    q = TwoStackQueue()
    for t in ("TH01", "TH02", "TH03"):
        q.enqueue(t)
    print("Xử lý:", q.dequeue(), q.dequeue())
    print("Đầu hàng:", q.peek())
    print("Xử lý:", q.dequeue())