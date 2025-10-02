#Câu 7: Nhập vào một ngày (ngày, tháng, năm). Tìm ngày kế sau ngày vừa nhập (ngày/tháng/năm).
import datetime
def tim_ngay_ke_tiep(ngay, thang, nam):
    try:
        ngay_hien_tai = datetime.date(nam, thang, ngay)

        ngay_ke_tiep = ngay_hien_tai + datetime.timedelta(days=1)

        return ngay_ke_tiep.strftime("%d/%m/%Y")

    except ValueError:
        return "Ngày không hợp lệ!"
ngay = int(input("Nhập ngày: "))
thang = int(input("Nhập tháng: "))
nam = int(input("Nhập năm: "))

ket_qua = tim_ngay_ke_tiep(ngay, thang, nam)
print("Ngày kế tiếp là:", ket_qua)