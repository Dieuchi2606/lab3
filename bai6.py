# bai6.py

import csv

ds_hop_le = []
ds_loi = []

with open("diemlop.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)

    for dong in reader:
        ma = dong["MaSV"]
        ten = dong["HoTen"]
        diem_text = dong["Diem"]

        try:
            diem = float(diem_text)

            if 0 <= diem <= 10:
                ds_hop_le.append((ma, ten, diem))
            else:
                ds_loi.append(f"{ma},{ten},{diem_text} -> Diem ngoai khoang 0-10")
        except ValueError:
            print(f"Loi: diem cua {ma} - {ten} khong phai la so")
            ds_loi.append(f"{ma},{ten},{diem_text} -> Diem khong hop le")

# Tính điểm trung bình hợp lệ
if len(ds_hop_le) > 0:
    dtb = sum(sv[2] for sv in ds_hop_le) / len(ds_hop_le)
    print("Diem trung binh du lieu hop le:", round(dtb, 2))
else:
    print("Khong co du lieu hop le")

# Ghi file lỗi
with open("loi.txt", "w", encoding="utf-8") as f:
    for loi in ds_loi:
        f.write(loi + "\n")

print("Da ghi cac dong loi vao file loi.txt")