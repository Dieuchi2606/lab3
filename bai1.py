# bai1.py

ds_sinh_vien = [
    ("SV01", "Nguyen Van A", 8.5),
    ("SV02", "Tran Thi B", 7.0),
    ("SV03", "Le Van C", 9.2),
    ("SV04", "Pham Thi D", 6.8),
    ("SV05", "Hoang Van E", 8.0),
    ("SV06", "Do Thi F", 5.5),
    ("SV07", "Nguyen Van G", 4.9),
    ("SV08", "Tran Thi H", 8.7)
]

print("DANH SACH SINH VIEN:")
for sv in ds_sinh_vien:
    print(sv)

# Tìm sinh viên có điểm cao nhất
sv_max = ds_sinh_vien[0]
for sv in ds_sinh_vien:
    if sv[2] > sv_max[2]:
        sv_max = sv

print("\nSinh vien co diem cao nhat:")
print(sv_max)

# Tính điểm trung bình
tong_diem = 0
for sv in ds_sinh_vien:
    tong_diem += sv[2]

dtb = tong_diem / len(ds_sinh_vien)
print("\nDiem trung binh cua lop:", round(dtb, 2))

# In danh sách sinh viên có điểm >= 8
print("\nSinh vien co diem >= 8:")
for sv in ds_sinh_vien:
    if sv[2] >= 8:
        print(sv)