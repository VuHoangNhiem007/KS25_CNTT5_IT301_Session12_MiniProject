"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu VoltGo; lỗi nhập liệu không làm dừng chương trình."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)
    while True:
        try:
            lua_chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:
            break

        try:
            if not lua_chon.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
            else:
                chuc_nang = int(lua_chon)
                if chuc_nang == 0:
                    print("Tạm biệt!")
                    break
                elif chuc_nang == 1:
                    bien_so = input("Biển số: ")
                    pin = input("Phần trăm pin: ")
                    loai, bs = tram.xe_den(bien_so, pin)
                    ten_hang = "hàng ưu tiên" if loai == "uu_tien" else "hàng thường"
                    print(f"Đã xếp {bs} vào {ten_hang}.")
                elif chuc_nang == 2:
                    bs = tram.goi_xe()
                    if bs is None:
                        print("Không có xe đang chờ.")
                    else:
                        print(f"Mời xe {bs} vào trụ sạc.")
                elif chuc_nang == 3:
                    bs = chuan_hoa_bien_so(input("Biển số: "))
                    if tram.roi_hang(bs):
                        print(f"Xe {bs} đã rời hàng chờ.")
                    else:
                        print("Lỗi: Không tìm thấy xe trong hàng chờ")
                elif chuc_nang == 4:
                    uu_tien = tram.hang_uu_tien.to_list()
                    thuong = tram.hang_thuong.to_list()
                    print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")
                    print(f"Thường ({len(thuong)}): {noi(thuong)}")
                    print(f"Vừa gọi: {noi(list(tram.gan_day))}")
                elif chuc_nang == 5:
                    bs = chuan_hoa_bien_so(input("Biển số: "))
                    lich.dat_lich(bs)
                    print(f"Đã đặt lịch cho {bs}.")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")
                elif chuc_nang == 6:
                    bs = chuan_hoa_bien_so(input("Biển số: "))
                    if lich.huy_lich(bs):
                        print(f"Đã huỷ lịch của {bs}.")
                        print(f"Lịch sạc: {noi(lich.ds_lich)}")
                    else:
                        print("Lỗi: Không có lịch của xe này")
                        print(f"Lịch sạc: {noi(lich.ds_lich)}")
                elif chuc_nang == 7:
                    bs = lich.hoan_tac()
                    if bs is None:
                        print("Không có thao tác để hoàn tác.")
                    else:
                        print(f"Đã hoàn tác thao tác của {bs}.")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")
                elif chuc_nang == 8:
                    bs = lich.lam_lai()
                    if bs is None:
                        print("Không có thao tác để làm lại.")
                    else:
                        print(f"Đã làm lại thao tác của {bs}.")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")
                elif chuc_nang == 9:
                    kwh_text = input("Số kWh: ").strip()
                    try:
                        kwh = int(kwh_text)
                        if str(kwh) != kwh_text or not 1 <= kwh <= 200:
                            raise ValueError
                    except ValueError:
                        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                    print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")
                elif chuc_nang == 10:
                    print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                    for dong in do_goi_het([20000, 40000, 80000]):
                        print(" | ".join(str(x) for x in dong))
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except ValueError as loi:
            print(f"Lỗi: {loi}")
        except EOFError:
            break
        print()


if __name__ == "__main__":
    main()
