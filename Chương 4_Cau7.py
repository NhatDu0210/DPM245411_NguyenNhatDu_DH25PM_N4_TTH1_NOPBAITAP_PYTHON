# Câu 7: Tính và xuất độ dài đoạn AB 
import math
xA = float(input("Nhập xA: "))
yA = float(input("Nhập yA: "))
xB = float(input("Nhập xB: "))
yB = float(input("Nhập yB: "))

dAB = math.sqrt((xB - xA)**2 + (yB - yA)**2)

print("Độ dài đoạn AB là:", dAB)