# bai3.py

ds_diem = [7.5, 8.0, 4.5, 9.0, 6.0, 5.5, 8.5, 3.0]

# Danh sách điểm đạt
diem_dat = [diem for diem in ds_diem if diem >= 5]
print("Danh sach diem dat:", diem_dat)

# Danh sách bình phương của điểm đạt
binh_phuong = [diem ** 2 for diem in ds_diem if diem >= 5]
print("Binh phuong cua diem dat:", binh_phuong)

# Tạo từ điển xếp loại
xep_loai = {
    i + 1: (
        "A" if diem >= 8 else
        "B" if diem >= 6.5 else
        "C" if diem >= 5 else
        "F"
    )
    for i, diem in enumerate(ds_diem)
}

print("Tu dien xep loai:")
for stt, loai in xep_loai.items():
    print(f"Sinh vien {stt}: {loai}")