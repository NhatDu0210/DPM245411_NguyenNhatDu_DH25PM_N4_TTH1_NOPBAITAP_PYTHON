# Câu 13: Hàm kiểm tra số hoàn thiện, số thịnh vượng 
import math
def tinh_tong_uoc_so(n):
    if n <= 1:
        return 0
        
    tong = 1  # Bắt đầu với 1 vì 1 luôn là ước số (cho n > 1)
    
    # Duyệt hiệu quả từ 2 đến căn bậc hai của n
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            # Nếu i là ước số, cộng i vào tổng
            tong += i
            # Nếu i không phải là căn bậc hai, cộng cặp của nó (n // i)
            # (ví dụ: nếu n=12, i=2, thì n//i = 6)
            if i * i != n:
                tong += n // i
                
    return tong

# a) Kiểm tra số hoàn thiện (Perfect number)
def la_so_hoan_thien(n):
    """
    Kiểm tra n có phải là số hoàn thiện không.
    Số hoàn thiện là số có tổng các ước thực sự bằng chính nó.
    """
    if n <= 0:  # Theo định nghĩa, số hoàn thiện là số nguyên dương
        return False
    return tinh_tong_uoc_so(n) == n

# b) Kiểm tra số thịnh vượng (Abundant number)
def la_so_thinh_vuong(n):
    """
    Kiểm tra n có phải là số thịnh vượng không.
    Số thịnh vượng là số có tổng các ước thực sự lớn hơn chính nó.
    """
    if n <= 0: # Theo định nghĩa, số thịnh vượng là số nguyên dương
        return False
    return tinh_tong_uoc_so(n) > n