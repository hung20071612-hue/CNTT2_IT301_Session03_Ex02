import sys


def tim_do_sau(gioi_han):
    gioi_han_cu = sys.getrecursionlimit()
    sys.setrecursionlimit(gioi_han)
    sau_nhat = 0

    def di_sau(tang):
        nonlocal sau_nhat
        sau_nhat = tang
        di_sau(tang + 1)

    try:
        di_sau(1)
    except RecursionError:
        pass
    finally:
        sys.setrecursionlimit(gioi_han_cu)

    return sau_nhat


if __name__ == "__main__":
    mac_dinh = sys.getrecursionlimit()
    print("Giới hạn mặc định:", mac_dinh)
    print("Độ sâu chạy được (mặc định):", tim_do_sau(mac_dinh))
    print("Độ sâu chạy được (giới hạn 5000):", tim_do_sau(5000))