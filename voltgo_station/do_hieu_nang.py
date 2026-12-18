"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Đo thời gian lấy hết list, LinkedQueue và deque; trả thời gian theo mili giây."""
    ket_qua = []
    for n in cac_n:
        ds_list = list(range(n))
        hang_lien_ket = LinkedQueue()
        hang_deque = deque()
        for i in range(n):
            hang_lien_ket.enqueue(i)
            hang_deque.append(i)

        def lay_list():
            while ds_list:
                ds_list.pop(0)

        def lay_linked():
            while not hang_lien_ket.is_empty():
                hang_lien_ket.dequeue()

        def lay_deque():
            while hang_deque:
                hang_deque.popleft()

        ms_list = timeit.timeit(lay_list, number=1) * 1000
        ms_linked = timeit.timeit(lay_linked, number=1) * 1000
        ms_deque = timeit.timeit(lay_deque, number=1) * 1000
        ket_qua.append((n, round(ms_list, 1), round(ms_linked, 1), round(ms_deque, 1)))
    return ket_qua
