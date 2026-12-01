jumlah_total = 0
total = 0

print("Pemesenan Laundry")
print("1. Cuci Kering   Rp5000/kg")
print("2. Cuci Setrika  Rp8000/kg")
print("3. Express       Rp12000/kg")
print("0. Selesai.")

while True:
    kode = int(input("Kode layanan: "))

    if kode == 0:
        break

    if kode == 1:
        harga = 5000
    elif kode == 2:
        harga = 8000
    elif kode == 3:
        harga = 12000
    else:
        print("kode layanan tidak tersedia.")
        continue

    berat = int(input("Berat cucian (kg): "))

    if berat < 1:
        print("Berat tidak valid.")
        continue

    subtotal = harga * berat
    jumlah_total += berat
    total += subtotal
    print(f"Subtotal: Rp{subtotal}")

if total >= 100000:
    diskon = total * 10 // 100
else:
    diskon = 0

total_bayar = total - diskon

print("\nNOTA:")
print(f"Total Berat     : {jumlah_total} kg")
print(f"Total Biaya     : Rp{total}")
print(f"Diskon          : Rp{diskon}")
print(f"Total Bayar     : Rp{total_bayar}")
print("Program Selesai.")