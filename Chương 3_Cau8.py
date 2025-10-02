#Câu 8: Nhập vào 2 giá trị a, b và phép toán ‘+’, ‘-’, ‘*’, ‘/’ . Hãy xuất kết quả theo đúng phép toán đã nhập
def tinh_toan(a, b, phep_toan):
    if phep_toan == '+':
        return a + b
    elif phep_toan == '-':
        return a - b
    elif phep_toan == '*':
        return a * b
    elif phep_toan == '/':
        if b != 0:
            return a / b
        else:
            return "Lỗi: Không thể chia cho 0"
    else:
        return "Lỗi: Phép toán không hợp lệ"
try:
    a = float(input("Nhập số a: "))
    b = float(input("Nhập số b: "))
    phep_toan = input("Nhập phép toán (+, -, *, /): ")

    ket_qua = tinh_toan(a, b, phep_toan)
    print("Kết quả:", ket_qua)

except ValueError:
    print("Lỗi: Vui lòng nhập số hợp lệ!")