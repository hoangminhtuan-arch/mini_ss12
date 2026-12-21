"""Phần 1 (FR-04, AI-0): bộ test tự viết cho LinkedQueue, LinkedStack và LichSac.
Dùng assert và try/except (không dùng pytest.raises).
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_bao_loi():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.roi_hang("51K-111.11") is False
    try:
        q.dequeue()
        assert False, "Phải báo IndexError khi dequeue hàng rỗng"
    except IndexError as error:
        assert str(error) == "hàng đợi rỗng"


def test_queue_mot_phan_tu_va_them_lai():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.size() == 1
    assert q.head is q.tail
    assert q.dequeue() == "A"
    assert q.head is None and q.tail is None and q.size() == 0
    q.enqueue("B")
    assert q.head.value == "B" and q.tail.value == "B" and q.size() == 1


def test_queue_roi_hang_cac_vi_tri():
    q = LinkedQueue()
    for x in ["A", "B", "C", "D"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C", "D"] and q.head.value == "B" and q.size() == 3
    assert q.roi_hang("D") is True
    assert q.to_list() == ["B", "C"] and q.tail.value == "C" and q.size() == 2
    assert q.roi_hang("C") is True
    assert q.to_list() == ["B"] and q.head is q.tail and q.size() == 1
    assert q.roi_hang("B") is True
    assert q.head is None and q.tail is None and q.size() == 0
    assert q.roi_hang("X") is False


def test_stack_rong_clear_va_push_lai():
    s = LinkedStack()
    for thao_tac in (s.pop, s.peek):
        try:
            thao_tac()
            assert False, "Phải báo IndexError khi ngăn xếp rỗng"
        except IndexError as error:
            assert str(error) == "ngăn xếp rỗng"
    s.push(10)
    s.push(20)
    assert s.size() == 2 and s.peek() == 20
    s.clear()
    assert s.is_empty() is True and s.size() == 0 and s.head is None
    s.push(30)
    assert s.pop() == 30 and s.size() == 0


def test_lich_sac_bien_va_trung():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False
    lich.dat_lich("51K-111.11")
    try:
        lich.dat_lich("51K-111.11")
        assert False, "Phải báo ValueError khi đặt trùng"
    except ValueError as error:
        assert str(error) == "Xe đã có lịch sạc"


def test_lich_sac_hoan_tac_huy_o_cuoi_va_giua():
    lich = LichSac()
    for bs in ["51K-111.11", "51K-222.22", "51K-333.33"]:
        lich.dat_lich(bs)
    assert lich.huy_lich("51K-333.33") is True
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11"]
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]
    assert lich.lam_lai() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]


def test_lich_sac_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
