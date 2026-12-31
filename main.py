# DATA PRODUK
produk = [
    ("A1", "Buku Tulis", 15000),
    ("A2", "Pulpen", 5000),
    ("A3", "Penggaris", 8000),
    ("A4", "Tas", 120000),
    ("A5", "Botol Minum", 45000)
]

# KERANJANG BELANJA 
keranjang = []

# 1. MENAMPILKAN PRODUK DAN PROMO
def tampilkan_produk():

    print("\n========== DAFTAR PRODUK ==========")
    print(f"{'KODE':<8} {'NAMA':<17} {'HARGA'}")
    print("-----------------------------------")

    for kode, nama, harga in produk:
        print(f"{kode:<8} {nama:<17} Rp{harga:,.0f}")

    print("\n========== INFORMASI DISKON ==========")
    print("Belanja Rp100.000 - Rp199.999 : 5%")
    print("Belanja Rp200.000 - Rp299.999 : 10%")
    print("Belanja Rp300.000 ke atas     : 15%")
    print("Belanja di bawah Rp100.000    : Tidak ada diskon")

    print("\n========== MEMBER STORE ==========")
    print("Member mendapatkan tambahan diskon 5%")

# 2. PROSES BELANJA
def mulai_belanja():

    print("\n========== MULAI BELANJA ==========")
    print("Masukkan kode produk.")
    print("Ketik 0 jika sudah selesai.")

    while True:

        kode = input("\nKode produk: ").upper()

        if kode == "0":
            break

        barang = None

        # Mencari produk
        for p in produk:
            if p[0] == kode:
                barang = p
                break

        if barang is None:
            print("Kode produk tidak ditemukan!")
            continue

        try:
            jumlah = int(input(f"Jumlah {barang[1]}: "))

            if jumlah <= 0:
                print("Jumlah harus lebih dari 0!")
                continue

            ditemukan = False

            # Mengecek barang yang sudah ada
            for item in keranjang:
                if item["kode"] == kode:
                    item["jumlah"] += jumlah
                    ditemukan = True
                    break

            # Menambahkan barang baru
            if not ditemukan:
                keranjang.append({
                    "kode": barang[0],
                    "nama": barang[1],
                    "harga": barang[2],
                    "jumlah": jumlah
                })

            print(f"{barang[1]} berhasil ditambahkan!")

        except ValueError:
            print("Jumlah harus berupa angka!")

    print("\nSelesai memasukkan barang!")

# 3. MELIHAT KERANJANG
def lihat_keranjang():

    print("\n========== KERANJANG BELANJA ==========")

    if len(keranjang) == 0:
        print("Keranjang masih kosong!")
        return

    total = 0

    print(f"{'NO':<5} {'NAMA BARANG':<17} {'JUMLAH':<8} SUBTOTAL")

    for nomor, item in enumerate(keranjang, start=1):

        subtotal = item["harga"] * item["jumlah"]
        total += subtotal

        print(
            f"{nomor:<5} "
            f"{item['nama']:<17} "
            f"{item['jumlah']:<8} "
            f"Rp{subtotal:,.0f}"
        )

    print("-----------------------------------------")
    print(f"TOTAL BELANJA: Rp{total:,.0f}")

# 4. MENGEDIT KERANJANG
def edit_keranjang():

    while True:

        lihat_keranjang()

        if len(keranjang) == 0:
            return

        print("\n========== EDIT KERANJANG ==========")
        print("Masukkan nomor barang yang ingin diubah.")
        print("Masukkan 0 untuk selesai mengedit.")

        try:
            nomor = int(input("Nomor barang: "))

            if nomor == 0:
                break

            if nomor < 1 or nomor > len(keranjang):
                print("Nomor barang tidak tersedia!")
                continue

            item = keranjang[nomor - 1]

            print(f"\nBarang: {item['nama']}")
            print(f"Jumlah sekarang: {item['jumlah']}")

            jumlah_baru = int(
                input("Jumlah baru (0 untuk hapus): ")
            )

            if jumlah_baru < 0:
                print("Jumlah tidak boleh negatif!")

            elif jumlah_baru == 0:
                keranjang.remove(item)
                print("Barang berhasil dihapus!")

            else:
                item["jumlah"] = jumlah_baru
                print("Jumlah berhasil diubah!")

        except ValueError:
            print("Masukkan nomor dan jumlah berupa angka!")

    print("\nSelesai mengedit keranjang!")

# 5. MENGHITUNG DISKON
def hitung_diskon(total, member):

    if total >= 300000:
        diskon = 0.15

    elif total >= 200000:
        diskon = 0.10

    elif total >= 100000:
        diskon = 0.05

    else:
        diskon = 0

    # Tambahan diskon member
    if member:
        diskon += 0.05

    potongan = total * diskon
    total_bayar = total - potongan

    return diskon, potongan, total_bayar

# 6. CHECKOUT DAN PEMBAYARAN
def checkout():

    if len(keranjang) == 0:
        print("\nKeranjang masih kosong!")
        return False

    total = 0

    for item in keranjang:
        total += item["harga"] * item["jumlah"]

    # Memeriksa status member
    while True:

        member = input(
            "\nApakah Anda memiliki member? (Ya/Tidak): "
        ).lower()

        if member == "ya":
            member = True
            break

        elif member == "tidak":
            member = False
            break

        else:
            print("Masukkan Ya atau Tidak!")

    # Menghitung diskon
    diskon, potongan, total_bayar = hitung_diskon(
        total, member
    )

    # Menampilkan rincian checkout
    print("\n========== CHECKOUT ==========")
    print(f"Status Member  : {'Member' if member else 'Non-Member'}")
    print(f"Total Belanja  : Rp{total:,.0f}")
    print(f"Total Diskon   : {diskon * 100:.0f}%")
    print(f"Potongan       : Rp{potongan:,.0f}")
    print("--------------------------------")
    print(f"TOTAL BAYAR    : Rp{total_bayar:,.0f}")
    print("--------------------------------")

    # PROSES PEMBAYARAN
    while True:

        try:
            uang = int(input("\nMasukkan uang pembayaran: Rp"))

            if uang < 0:
                print("Nominal tidak boleh negatif!")

            elif uang < total_bayar:
                print("Uang pembayaran kurang! Silakan ulangi.")

            else:
                kembalian = uang - total_bayar
                break

        except ValueError:
            print("Masukkan nominal berupa angka!")

    # STRUK PEMBAYARAN
    print("\n========== STRUK PEMBAYARAN ==========")
    print(f"Status Member : {'Member' if member else 'Non-Member'}")
    print(f"Total Belanja : Rp{total:,.0f}")
    print(f"Diskon        : Rp{potongan:,.0f}")
    print(f"Total Bayar   : Rp{total_bayar:,.0f}")
    print(f"Uang Tunai    : Rp{uang:,.0f}")
    print(f"Kembalian     : Rp{kembalian:,.0f}")
    print("======================================")

    # MENYIMPAN TRANSAKSI
    with open("riwayat.txt", "a", encoding="utf-8") as file:

        file.write("\n========== TRANSAKSI ==========\n")

        file.write(
            f"Status Member : {'Member' if member else 'Non-Member'}\n"
        )

        for item in keranjang:

            subtotal = item["harga"] * item["jumlah"]

            file.write(
                f"{item['nama']} x{item['jumlah']} "
                f"= Rp{subtotal:,.0f}\n"
            )

        file.write(f"Total Belanja : Rp{total:,.0f}\n")
        file.write(f"Diskon        : Rp{potongan:,.0f}\n")
        file.write(f"Total Bayar   : Rp{total_bayar:,.0f}\n")
        file.write(f"Uang Tunai    : Rp{uang:,.0f}\n")
        file.write(f"Kembalian     : Rp{kembalian:,.0f}\n")

    print("\nTransaksi berhasil disimpan!")

    # Mengosongkan keranjang
    keranjang.clear()

    return True

# 7. MELIHAT RIWAYAT TRANSAKSI
def lihat_riwayat():

    print("\n========== RIWAYAT TRANSAKSI ==========")

    try:

        with open("riwayat.txt", "r", encoding="utf-8") as file:

            isi = file.read()

            if isi:
                print(isi)

            else:
                print("Belum ada transaksi!")

    except FileNotFoundError:
        print("File riwayat belum tersedia!")

# PROGRAM UTAMA
print("\n=========================================")
print("||    WELCOME TO ALARA CORNER STORE    ||")
print("||    -Smart Shopping, Easy Living-    ||")
print("=========================================")

# Menampilkan produk saat program dimulai
tampilkan_produk()

# PROSES UTAMA
while True:

    # Memulai belanja
    mulai_belanja()

    # Menampilkan keranjang
    lihat_keranjang()

    # Memeriksa keranjang kosong
    if len(keranjang) == 0:

        print("\nBelum ada barang di keranjang.")

        ulang = input(
            "Ingin mulai belanja? (Ya/Tidak): "
        ).lower()

        if ulang == "ya":
            continue

        else:
            break

    # PILIHAN TINDAKAN
    while True:

        print("\n========== PILIHAN TINDAKAN ==========")
        print("1. Ubah atau hapus barang")
        print("2. Tambah barang lagi")
        print("3. Lanjut checkout")
        print("4. Lihat riwayat transaksi")

        pilihan = input("Pilih tindakan: ")

        if pilihan == "1":
            edit_keranjang()
        elif pilihan == "2":
            break
        elif pilihan == "3":
            break
        elif pilihan == "4":
            lihat_riwayat()
        else:
            print("Pilihan tidak tersedia!")

    # Jika pengguna ingin menambah barang
    if pilihan == "2":
        continue

    # Jika semua barang dihapus
    if len(keranjang) == 0:

        print("\nKeranjang kosong!")
        continue

    # PROSES CHECKOUT
    berhasil = checkout()

    if berhasil:

        print("\n=============== TRANSAKSI SELESAI ===============")
        print("TERIMA KASIH TELAH BERBELANJA DI ALARA CORNER STORE")

        lanjut = input(
            "\nIngin melakukan transaksi baru? (Ya/Tidak): "
        ).lower()

        if lanjut != "ya":
            break

print("\nTerima kasih telah berbelanja di Alara Corner Store!")