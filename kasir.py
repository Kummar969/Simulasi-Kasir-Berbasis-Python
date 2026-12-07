# Version 1.01.01 Local
#KASIR ZANS
import datetime
import random

# DATA TRANSAKSI
now = datetime.datetime.now()
id_transaksi = "ZNS-" + str(random.randint(100000, 999999))

daftar_barang = []

# FUNGSI BANTU
def rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")

def input_angka(pesan):
    while True:
        try:
            angka = int(input(pesan))
            if angka <= 0:
                print("| Masukkan angka lebih dari 0!")
                continue
            return angka
        except ValueError:
            print("| Input harus berupa angka!")

def format_nama_produk(nama, batas=20):
    nama = nama.upper()
    return [
        nama[i:i + batas]
        for i in range(0, len(nama), batas)
    ]

print("\n" + "=" * 48)
print("                     KASIR ZANS")
print("=" * 48)

print(f" ID Transaksi : {id_transaksi}")
print (" Lokasi       : Kota Medan")
print(f" Tanggal      : {now.strftime('%d-%m-%Y')}")
print(f" Waktu        : {now.strftime('%H:%M:%S')}")

print("=" * 48)


# INPUT BARANG
while True:
    print("\n" + "-" * 48)
    print("                    INPUT BARANG")
    print("-" * 48)

    # Nama produk
    while True:
        nama_barang = input("| Nama Produk : ").strip().upper()
        if not nama_barang:
            print("| Nama produk tidak boleh kosong!")
        else:
            break

    # Jumlah dan harga
    jumlah_barang = input_angka("| Jumlah Barang : ")
    harga_barang  = input_angka("| Harga Satuan  : ")

    # Menghitung subtotal
    total_harga = jumlah_barang * harga_barang

    # Menyimpan data barang
    daftar_barang.append({
        "nama": nama_barang,
        "jumlah": jumlah_barang,
        "harga": harga_barang,
        "total": total_harga
    })

    print("\n| Barang berhasil ditambahkan!")
    print(f"| Subtotal : {rupiah(total_harga)}")

    # Opsi penambahan barang
    while True:
        tambah_barang = input(
            "\n| Tambah barang lainnya? (y/n): "
        ).lower()
        if tambah_barang in ["y", "n"]:
            break
        print("| Pilih y atau n!")
    if tambah_barang == "n":
        break

#PROSES TOTAL BELANJA
total_belanja = sum(
    barang["total"] for barang in daftar_barang
)
# METODE PEMBAYARAN
print("\n| METODE PEMBAYARAN")
print("| 1. Cash")
print("| 2. Transfer")

while True:
    pilihan = input("| Pilih metode (1/2): ")
    if pilihan == "1":
        metode_pembayaran = "Cash"
        break
    elif pilihan == "2":
        metode_pembayaran = "Transfer"
        break
    else:
        print("| Pilihan tidak valid! Pilih 1 atau 2.")

#PROSES PEMBAYARAN
print("\n| DETAIL PEMBAYARAN")
print(f"| Metode Pembayaran : {metode_pembayaran}")
print(f"| Total Tagihan     : {rupiah(total_belanja)}")

#DETAIL PEMBELIAN
print("\n" + "=" * 48)
print("                   DETAIL PEMBELIAN")
print("=" * 48)

print(f"{'NO':<4}{'NAMA PRODUK':<21}{'QTY':>5}{'TOTAL':>18}")
print("-" * 48)

for index, barang in enumerate(daftar_barang, start=1):
    baris_nama = format_nama_produk(barang["nama"])
    for i, nama in enumerate(baris_nama):
        if i == 0:
            print(
                f"{index:<4}"
                f"{nama:<21}"
                f"{barang['jumlah']:>5}"
                f"{rupiah(barang['total']):>18}"
            )
        else:
            print(f"{'':<4}{nama:<21}")
print(
    f"{'-' * 48}\n"
    f"{'TOTAL BELANJA':<29}"
    f"{rupiah(total_belanja):>19}"
)
print("=" * 48)


while True:
    nominal_uang = input_angka("| Nominal Pembayaran: ")
    # Menghitung kembalian
    kembalian = nominal_uang - total_belanja
    if kembalian >= 0:
        status = "BERHASIL"
        print("\n| Pembayaran berhasil!")
        break
    else:
        kekurangan = abs(kembalian)
        print("\n| PEMBAYARAN GAGAL!")
        print(f"| Uang Anda kurang : {rupiah(kekurangan)}")
        print("| Silakan masukkan nominal pembayaran kembali.")


#STRUK AKHIR
print("\n\n" + "=" * 48)
print("                     KASIR ZANS  ")
print("                   STRUK PEMBELIAN")
print("=" * 48)

print(f" ID Transaksi : {id_transaksi}")
print(f" Tanggal      : {now.strftime('%d-%m-%Y')}")
print(f" Waktu        : {now.strftime('%H:%M:%S')}")
print(f" Metode       : {metode_pembayaran}")

print("-" * 48)

print(f"{'NO':<4}{'NAMA PRODUK':<21}{'QTY':>5}{'TOTAL':>18}")
print("-" * 48)

for index, barang in enumerate(daftar_barang, start=1):
    baris_nama = format_nama_produk(barang["nama"])
    for i, nama in enumerate(baris_nama):
        if i == 0:
            print(
                f"{index:<4}"
                f"{nama:<21}"
                f"{barang['jumlah']:>5}"
                f"{rupiah(barang['total']):>18}"
            )
        else:
            print(f"{'':<4}{nama:<21}")
        print("-" * 48)
print(
    f"{'TOTAL BELANJA':<29}"
    f"{rupiah(total_belanja):>19}"
)
print(
    f"{'UANG DIBAYARKAN':<29}"
    f"{rupiah(nominal_uang):>19}"
)

print(
    f"{'KEMBALIAN':<29}"
    f"{rupiah(kembalian):>19}"
)

print("=" * 48)
print(f" STATUS PEMBAYARAN : {status}")
print(" Terima kasih telah berbelanja!")
print("=" * 48)
print("                  TERIMA KASIH")
print("                   KASIR ZANS ")
print("=" * 48)
