#Câu 18: Vẽ các hình dưới đây
def hinh_vuong_rong(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or i == n-1 or j == 0 or j == n-1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

def hinh_chu_X(n):
    for i in range(n):
        for j in range(n):
            if j == i or j == n - i - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

def hinh_chu_Z(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or i == n-1 or j == n - i - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

# ---------------- Main -----------------
print("Chọn hình muốn vẽ:")
print("1. Hình vuông rỗng")
print("2. Hình chữ X")
print("3. Hình chữ Z")

chon = int(input("Nhập lựa chọn (1-3): "))
n = int(input("Nhập chiều cao n: "))

if chon == 1:
    hinh_vuong_rong(n)
elif chon == 2:
    hinh_chu_X(n)
elif chon == 3:
    hinh_chu_Z(n)
else:
    print("Lựa chọn không hợp lệ!")