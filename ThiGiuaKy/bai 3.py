n = int(input("nhập số 5 "))

for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

for i in range(1,n+1):
    khoang_trang= " " *(n-i)

    if i == 1:
        print(khoang_trang +"*")

    elif i == n:
        print(" *"*n)

    else:
        khoang_trang_giua = " " * (2*i-3)
        print(khoang_trang + "*" +khoang_trang_giua +"*")
