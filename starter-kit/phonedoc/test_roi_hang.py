"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("BH-111")
    q.enqueue("BH-222")
    q.enqueue("BH-333")

    assert q.roi_hang("BH-333") is True
    assert q.to_list() == ["BH-111", "BH-222"]
    assert q.size() == 2
    assert q.head.value == "BH-111"
    assert q.tail is not None
    assert q.tail.value == "BH-222"
    assert q.tail.next is None

    # Thêm máy mới sau khi máy cuối rời hàng để bắt lỗi quên cập nhật tail
    q.enqueue("BH-444")
    assert q.to_list() == ["BH-111", "BH-222", "BH-444"]
    assert q.size() == 3
    assert q.tail.value == "BH-444"


def test_roi_may_dau_hang():
    q = LinkedQueue()
    q.enqueue("BH-111")
    q.enqueue("BH-222")
    q.enqueue("BH-333")

    assert q.roi_hang("BH-111") is True
    assert q.to_list() == ["BH-222", "BH-333"]
    assert q.size() == 2
    assert q.peek() == "BH-222"
    assert q.tail is not None
    assert q.tail.value == "BH-333"

    # Trường hợp hàng chỉ còn 1 máy (vừa là head vừa là tail)
    q_mot = LinkedQueue()
    q_mot.enqueue("BH-555")
    assert q_mot.roi_hang("BH-555") is True
    assert q_mot.to_list() == []
    assert q_mot.size() == 0
    assert q_mot.is_empty() is True
    assert q_mot.head is None
    assert q_mot.tail is None