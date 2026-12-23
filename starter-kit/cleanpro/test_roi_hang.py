"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")

    assert q.roi_hang("C") is True
    assert q.to_list() == ["A", "B"]
    assert q.size() == 2
    assert q.tail.value == "B"

    # Kiểm tra thêm đơn mới sau khi đã xóa cuối hàng
    # (Nếu bản code bị lỗi quên cập nhật tail, dòng này sẽ bị sai)
    q.enqueue("D")
    assert q.to_list() == ["A", "B", "D"]
    assert q.tail.value == "D"
    assert q.size() == 3


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")

    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C"]
    assert q.head.value == "B"
    assert q.peek() == "B"
    assert q.size() == 2