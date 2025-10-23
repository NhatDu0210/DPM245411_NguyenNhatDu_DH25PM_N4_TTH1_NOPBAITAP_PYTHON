# Câu 5: Xử lý chuỗi với các hàm cơ bản
def phan_tich_chuoi(chuoi):
    print(f"\n--- Câu 5: Phân tích chuỗi: '{chuoi}' ---")
    vowels = "aeiouAEIOU"
    
    hoa = 0
    thuong = 0
    so = 0
    dac_biet = 0
    khoang_trang = 0
    nguyen_am = 0
    phu_am = 0
    
    for char in chuoi:
        if char.isalpha():  # Nếu là chữ cái (a-z, A-Z)
            if char in vowels:
                nguyen_am += 1
            else:
                phu_am += 1
            
            if char.isupper():
                hoa += 1
            else: # char.islower()
                thuong += 1
        elif char.isdigit():  # Nếu là chữ số (0-9)
            so += 1
        elif char.isspace():  # Nếu là khoảng trắng (space, tab, newline)
            khoang_trang += 1
        else:  # Ký tự còn lại là ký tự đặc biệt
            dac_biet += 1
            
    print(f"- Bao nhiêu chữ IN HOA: {hoa}")
    print(f"- Bao nhiêu chữ in thường: {thuong}")
    print(f"- Bao nhiêu chữ la ký tự số: {so}")
    print(f"- Bao nhiêu chữ la ký tự đặc biệt: {dac_biet}")
    print(f"- Bao nhiêu chữ la khoảng trắng: {khoang_trang}")
    print(f"- Bao nhiêu chữ la Nguyên Âm (tiếng Anh): {nguyen_am}")
    print(f"- Bao nhiêu chữ la Phụ Âm (tiếng Anh): {phu_am}")
    print("-" * 30)