# Câu 8: Viết chương trình tính loga^x 
import math

# Nhập cơ số a và số x
a = float(input("Nhập cơ số a: "))
x = float(input("Nhập số x: "))

# Tính log_a(x)
if a > 0 and a != 1 and x > 0:
    result = math.log(x) / math.log(a)
    print(f"log_{a}({x}) = {result}")
else:
    print("Giá trị không hợp lệ! (a > 0, a ≠ 1, x > 0)")