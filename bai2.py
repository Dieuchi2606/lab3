# bai2.py

ds_mon = ["Python", "CSDL", "Python", "Java", "CSDL", "AI", "Python"]

# Loại bỏ trùng lặp
mon_khong_trung = set(ds_mon)
print("Cac mon khong trung lap:", mon_khong_trung)

# Đếm số lần xuất hiện
dem_mon = {}
for mon in ds_mon:
    if mon in dem_mon:
        dem_mon[mon] += 1
    else:
        dem_mon[mon] = 1

print("\nSo lan xuat hien cua tung mon:")
for mon, so_lan in dem_mon.items():
    print(mon, ":", so_lan)

# Môn được đăng ký nhiều nhất
mon_max = max(dem_mon, key=dem_mon.get)
print("\nMon duoc dang ky nhieu nhat:", mon_max, "-", dem_mon[mon_max], "lan")

# Sắp xếp giảm dần
sap_xep = sorted(dem_mon.items(), key=lambda x: x[1], reverse=True)
print("\nKet qua sap xep giam dan:")
for mon, so_lan in sap_xep:
    print(mon, ":", so_lan)