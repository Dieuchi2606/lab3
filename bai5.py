# bai5.py

ds_sinh_vien = []

# Đọc file
with open("sinhvien.txt", "r", encoding="utf-8") as f:
    for dong in f:
        dong = dong.strip()  # bỏ ký tự xuống dòng
        if dong:
            ma, ten, diem = dong.split(",")
            ds_sinh_vien.append((ma, ten, float(diem)))

# Thống kê
so_luong = len(ds_sinh_vien)
tong_diem = sum(sv[2] for sv in ds_sinh_vien)
dtb = tong_diem / so_luong

so_dat = sum(1 for sv in ds_sinh_vien if sv[2] >= 5)
so_khong_dat = so_luong - so_dat

# Ghi báo cáo
with open("baocao.txt", "w", encoding="utf-8") as f:
    f.write("BAO CAO THONG KE SINH VIEN\n")
    f.write(f"So luong sinh vien: {so_luong}\n")
    f.write(f"Diem trung binh: {round(dtb, 2)}\n")
    f.write(f"So sinh vien dat: {so_dat}\n")
    f.write(f"So sinh vien khong dat: {so_khong_dat}\n")

print("Da ghi bao cao vao file baocao.txt")