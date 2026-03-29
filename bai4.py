# bai4.py

def nhap_danh_sach():
    ds = []
    n = int(input("Nhap so luong sinh vien: "))
    for i in range(n):
        print(f"\nNhap sinh vien thu {i+1}:")
        ma = input("Ma SV: ")
        ten = input("Ho ten: ")
        diem = float(input("Diem: "))
        ds.append((ma, ten, diem))
    return ds


def tinh_diem_trung_binh(ds):
    tong = 0
    for sv in ds:
        tong += sv[2]
    return tong / len(ds)


def tim_sv_max(ds):
    sv_max = ds[0]
    for sv in ds:
        if sv[2] > sv_max[2]:
            sv_max = sv
    return sv_max


def xep_loai(diem):
    if diem >= 8:
        return "A"
    elif diem >= 6.5:
        return "B"
    elif diem >= 5:
        return "C"
    else:
        return "F"


def in_bao_cao(ds):
    print("\n===== BAO CAO TONG HOP =====")
    print("Danh sach sinh vien:")
    for ma, ten, diem in ds:
        print(f"{ma} - {ten} - {diem} - Xep loai: {xep_loai(diem)}")

    dtb = tinh_diem_trung_binh(ds)
    print("\nDiem trung binh:", round(dtb, 2))

    sv_max = tim_sv_max(ds)
    print("Sinh vien diem cao nhat:", sv_max)


# Chương trình chính
ds_sinh_vien = nhap_danh_sach()
in_bao_cao(ds_sinh_vien)