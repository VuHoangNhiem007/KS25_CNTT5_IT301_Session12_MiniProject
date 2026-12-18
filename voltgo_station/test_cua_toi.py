"""Các kiểm thử trường hợp biên cho FR-01 đến FR-03."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_lay_het_roi_them_lai():
    q = LinkedQueue()
    try:
        q.dequeue()
        assert False
    except IndexError as loi:
        assert str(loi) == "hàng đợi rỗng"
    q.enqueue("A")
    assert q.dequeue() == "A"
    assert q.head is None and q.tail is None and q.size() == 0
    q.enqueue("B")
    assert q.peek() == "B" and q.dequeue() == "B"


def test_queue_roi_node_dau_giua_cuoi_va_duy_nhat():
    q = LinkedQueue()
    for x in ["A", "B", "C", "D"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.roi_hang("C") is True
    assert q.roi_hang("D") is True
    assert q.to_list() == ["B"]
    assert q.roi_hang("B") is True
    assert q.head is None and q.tail is None and q.size() == 0
    assert q.roi_hang("X") is False


def test_queue_cap_nhat_tail_khi_xoa_cuoi():
    q = LinkedQueue()
    q.enqueue(1)
    q.enqueue(2)
    assert q.roi_hang(2) is True
    assert q.tail is q.head
    q.enqueue(3)
    assert q.to_list() == [1, 3]


def test_stack_rong_pop_peek_va_clear():
    s = LinkedStack()
    for ham in [s.pop, s.peek]:
        try:
            ham()
            assert False
        except IndexError as loi:
            assert str(loi) == "ngăn xếp rỗng"
    s.push(1)
    s.push(2)
    assert s.size() == 2 and s.peek() == 2
    s.clear()
    assert s.is_empty() and s.size() == 0 and s.head is None


def test_lich_dat_trung_khong_ghi_lich_su():
    lich = LichSac()
    lich.dat_lich("A")
    so_lich_su = lich._lich_su.size()
    try:
        lich.dat_lich("A")
        assert False
    except ValueError as loi:
        assert str(loi) == "Xe đã có lịch sạc"
    assert lich.ds_lich == ["A"]
    assert lich._lich_su.size() == so_lich_su


def test_lich_huy_o_dau_va_hoan_tac_giu_dung_vi_tri():
    lich = LichSac()
    for bs in ["A", "B", "C"]:
        lich.dat_lich(bs)
    assert lich.huy_lich("A") is True
    assert lich.ds_lich == ["B", "C"]
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == ["A", "B", "C"]


def test_lich_huy_khong_co_tra_false():
    lich = LichSac()
    assert lich.huy_lich("X") is False
    assert lich.ds_lich == []
    assert lich.hoan_tac() is None


def test_lich_thao_tac_moi_xoa_stack_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    assert lich.hoan_tac() == "A"
    lich.dat_lich("B")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["B"]


def test_lich_hoan_tac_lam_lai_nhieu_thao_tac():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == []
    assert lich.lam_lai() == "A"
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "B"]
