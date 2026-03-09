for i in range(111, 16, -2):
    print(i,end=" ")
print( )
print("các số nguyên tố khoảng 17 den 111")

import math
def kiem_tra_nguyen_to(n):
    if n <= 1:
        return False

    gioi_han=int(math.sqrt(n))

    for i in range(2,gioi_han+1):
        if n %i==0:
            return False

    return True


for so in range(17,112):
    if kiem_tra_nguyen_to(so)==True:
        print(so,end=" ")