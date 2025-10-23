#Câu 8: Tách lấy tên bài hát 
def lay_ten_file_day_du(path):
    return os.path.basename(path)
def lay_ten_file_goc(path):
    ten_day_du = os.path.basename(path)
    ten_goc, _ = os.path.splitext(ten_day_du)
    return ten_goc