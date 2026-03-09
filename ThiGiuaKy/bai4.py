n = int(input("nhập số lượng của mảng: "))

mang = []

for i in range(n):
    gia_tri = int(input(f"nhập phần tử thứ {i + 1}: "))
    mang.append(gia_tri)
print(f"mảng ban đầu trước khi sắp xếp: {mang}")
