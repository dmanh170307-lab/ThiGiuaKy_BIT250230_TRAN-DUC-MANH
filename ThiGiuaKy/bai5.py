
def chay_bai_1():
    print("bạn đang chạy bài 1")
    a = float(input("a=: "))
    b = float(input("b=: "))
    c = float(input("c=: "))
    so_lon_nhat = max(a, b, c)
    so_nho_nhat = min(a, b, c)
    print(f"số lớn nhất là {so_lon_nhat}")
    print(f"số nhỏ nhất là {so_nho_nhat} ")
    print("chạy xong bài1)")


def chay_bai_2():
    print("bạn đang chạy bài 2")
    for i in range(111, 16, -2):
        print(i, end=" ")
    print()
    print("các số nguyên tố trong khoảng 17 den 111")

    import math
    def kiem_tra_nguyen_to(n):
        if n <= 1:
            return False

        gioi_han = int(math.sqrt(n))

        for i in range(2, gioi_han + 1):
            if n % i == 0:
                return False

        return True

    for so in range(17, 112):
        if kiem_tra_nguyen_to(so) == True:
            print(so, end=" ")
    print("chạy xong bài2")


def chay_bai_3():
    print("bạn chạy bài 3")
    n = int(input("nhập số 5 "))

    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

    for i in range(1, n + 1):
        khoang_trang = " " * (n - i)

        if i == 1:
            print(khoang_trang + "*")

        elif i == n:
            print(" *" * n)

        else:
            khoang_trang_giua = " " * (2 * i - 3)
            print(khoang_trang + "*" + khoang_trang_giua + "*")

    print("chạy xong bài3")


def chay_bai_4():
    print("bạn đnag chạy bài 4")
    n = int(input("nhập số lượng của mảng: "))

    mang = []

    for i in range(n):
        gia_tri = int(input(f"nhập phần tử thứ {i + 1}: "))
        mang.append(gia_tri)
    print(f"mảng ban đầu trước khi sắp xếp: {mang}")
    print("chạy xong bài 4")


while True:
    print("chọn chương trình")
    print("1.chạy bài 1")
    print("2.chạy bài 2")
    print("3.chạy bài 3")
    print("4.chạy bài 4")
    print("5.thoát")


    lua_chon = input("bạn chọn chức năng(1-5): ")

    if lua_chon == '1':
        chay_bai_1()
    elif lua_chon == '2':
        chay_bai_2()
    elif lua_chon == '3':
        chay_bai_3()
    elif lua_chon == '4':
        chay_bai_4()
    elif lua_chon == '5':
        break
    else:
        print("\nchọn lại từ 1 đến 5")