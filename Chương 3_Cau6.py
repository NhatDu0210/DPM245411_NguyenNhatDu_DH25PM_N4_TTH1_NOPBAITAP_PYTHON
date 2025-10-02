#Câu 6: Nhập một số n có tối đa 2 chữ số. Hãy cho biết cách đọc ra dạng chữ.
def doc_so(n):
    don_vi = ["", "mốt", "hai", "ba", "bốn", "lăm", "sáu", "bảy", "tám", "chín"]
    hang_chuc = ["", "mười", "hai mươi", "ba mươi", "bốn mươi",
                 "năm mươi", "sáu mươi", "bảy mươi", "tám mươi", "chín mươi"]

    if n < 0 or n > 99:
        return "Số không hợp lệ"

    if n < 10:
        # Trường hợp 0-9
        so = ["không", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]
        return so[n].capitalize()
    else:
        chuc = n // 10
        dv = n % 10

        doc_chuc = hang_chuc[chuc]
        doc_dv = ""

        # Xử lý cách đọc đặc biệt
        if dv == 1 and chuc != 1:
            doc_dv = "mốt"
        elif dv == 5 and chuc != 0:
            doc_dv = "lăm"
        elif dv == 4 and chuc != 0:
            doc_dv = "tư"
        elif dv != 0:
            doc_dv = don_vi[dv]

        # Ghép chuỗi kết quả
        if dv == 0:
            return doc_chuc.capitalize()
        else:
            return f"{doc_chuc} {doc_dv}".capitalize()