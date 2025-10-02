#Câu 19: Tính giá trị biểu thức S
import math
def tinh_S(x, n):
    S = 0
    for k in range(n + 1):
        mu = 2 * k + 1
        S += (x ** mu) / math.factorial(mu)
    return S

# Chương trình chính
x = float(input("Nhap x: "))
n = int(input("Nhap n: "))

ket_qua = tinh_S(x, n)
print(f"S({x}, {n}) = {ket_qua}")