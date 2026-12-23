"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("BH-101")
    q.enqueue("BH-102")
    q.enqueue("BH-103")

    ket_qua = q.roi_hang("BH-103")
    q.enqueue("BH-104")

    assert ket_qua is True
    assert q.to_list() == ["BH-101", "BH-102", "BH-104"]
    assert q.size() == 3


def test_roi_may_dau_hang():
    q = LinkedQueue()
    q.enqueue("BH-201")
    q.enqueue("BH-202")

    ket_qua = q.roi_hang("BH-201")

    assert ket_qua is True
    assert q.dequeue() == "BH-202"