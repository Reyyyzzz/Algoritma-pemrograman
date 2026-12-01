print("=== PROGRAM REKAP PENJUALAN ===")
n = int(input("Jumlah hari: "))

if n <= 0:
    print("Jumlah data garus lebih dari 0.")
else:
    total_penjualan = 0
    jumlah_tercapai = 0
    jumlah_belum = 0
    for i in range(1, n + 1):
        penjualan = int(input(f"Penjualan hari ke-{i}: "))
        total_penjualan += penjualan
        if penjualan >= 100000:
            print("Status: Target tercapai")
            jumlah_tercapai +=1
        else:
            print("Status Belum Tercapai")
            jumlah_belum +=1
            rata_rata = total_penjualan / n
            print("/=== HASIL REKAP ===")
            print(f"Total penjualan: Rp{total-penjualan}")

print("Program selesai.")