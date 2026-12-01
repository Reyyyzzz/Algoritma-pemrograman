stok = 0
jumlah_transaksi = 0

print("Aplikasi Stok")
print("1. Cek Stok")
print("2. Barang Masuk")
print("3. Barang Keluar")

while True:
    pilihan = input("Pilih menu: ")

    if pilihan == "0":
        break
    elif pilihan == "1":
        print(f"Stok saat ini: {stok}")
    elif pilihan == "2":
        jumlah = int(input("Jumlah barang masuk: "))
        if jumlah <= 0:
            print("Jumlah tidak valid.")
            continue
        stok += jumlah
        jumlah_transaksi += 1
        print("Barang Masuk berhasil dicatat.")
    elif pilihan == "3":
        jumlah = int(input("Jumlah barang keluar: "))
        if jumlah <= 0 or jumlah > stok:
            print("Jumlah tidak valid atau melebihi stok.")
            continue
        stok -= jumlah
        jumlah_transaksi += 1
        print("Barang keluar berhasil dicatat.")
    else:
        print("Pilihan tidak tersedia.")

print("\nREKAP:")
print(f"Stok terakhir       : {stok}")
print(f"Transaksi Berhasil  : {jumlah_transaksi}")
print("Program Selesai.")