import json
# import time
# import sys

class Warna:
    HIJAU = "\033[92m"
    MERAH = "\033[91m"
    KUNING = "\033[93m"
    DEFAULT = "\033[0m"
# Format rupiah
def rupiah(uang):
    return f"Rp{uang:,}".replace(",", ".")

# def animasi_loading(text, durasi=1.5, interval=0.3):
#     end_time = time.time() + durasi
#     while time.time() < end_time:
#         for dot in ['.', '..', '...']:
#             sys.stdout.write(f"\r{text}{dot}")
#             sys.stdout.flush()
#             time.sleep(interval)
#     print("\r" + " " * (len(text) + 3), end="\r")

def uangKembali(uangMasuk, totbayar):
    uang_tambahan = 0
    kembalian = uangMasuk - totbayar
    kembalian_tam = 0
    uangTotal = uangMasuk
    if kembalian > 0:
        kembalian_tam = kembalian
        print(Warna.HIJAU,"✅ Pembayaran berhasil.",Warna.DEFAULT)
        # animasi_loading('Menghitung kembalian')
        print(f"Kembalian anda adalah {rupiah(kembalian_tam)}")
    elif kembalian == 0:
        print(Warna.HIJAU,"✅ Pembayaran berhasil.",Warna.DEFAULT)
        print("Uang anda pas.")
    else:
        print(f"Uang anda kurang sebesar {rupiah(-kembalian)}")
        while uang_tambahan + kembalian < 0:
            while True:
                n = input("Masukkan uang tambahan: ")
                try:
                    tambahan = int(n)
                    break
                except ValueError:
                    print(Warna.MERAH,"Input tidak valid, mohon masukkan angka.",Warna.DEFAULT)
            uang_tambahan += tambahan
            kembalian_tam = uang_tambahan + kembalian
            if kembalian_tam < 0:
                print(f"Masih kurang {rupiah(-kembalian_tam)}")
        uangTotal += uang_tambahan
        print(Warna.HIJAU,"✅ Pembayaran berhasil.",Warna.DEFAULT)
        if kembalian_tam > 0:
            # animasi_loading('Menghitung kembalian')
            print(f"Kembalian anda: {rupiah(kembalian_tam)}")
        else:
            print("Uang anda pas.")
    return kembalian_tam, uangTotal

# Menu
menu = {
    "makanan": {
        1: {"nama": "Nasi Goreng", "harga": 12000},
        2: {"nama": "Bakso", "harga": 10000},
        3: {"nama": "Mie Ayam", "harga": 11000},
        4: {"nama": "Soto", "harga": 13000},
    },
    "minuman": {
        1: {"nama": "Es Teh", "harga": 3000},
        2: {"nama": "Es Jeruk", "harga": 4000},
        3: {"nama": "Kopi", "harga": 5000},
        4: {"nama": "Air Mineral", "harga": 2500},
    }
}

def tampilkan_menu(jenis):
    print(f"\n--- Menu {jenis.capitalize()} ---")
    for kode, item in menu[jenis].items():
        print(f"{kode}. {item['nama']} - {rupiah(item['harga'])}")

def pilih_menu(jenis):
    tampilkan_menu(jenis)
    try:
        kode = int(input(f"Pilih nomor {jenis} (0 untuk tidak pesan): "))
        if kode == 0:
            return {"nama": "-", "jumlah": 0, "total": 0, "diskon": "-"}
        if kode not in menu[jenis]:
            print("Pilihan tidak valid.")
            return pilih_menu(jenis)
        print("\n# Jumlah pembelian lebih dari 5 dapat diskon 5%")
        jumlah = int(input(f"Berapa jumlah {menu[jenis][kode]['nama']} yang ingin dipesan? "))
        harga = menu[jenis][kode]['harga']
        total_awal = jumlah * harga

        if jumlah > 5:
            diskon = total_awal * 0.05
            total = total_awal - diskon
            diskon_info = f"5% ({rupiah(int(diskon))})"
        else:
            total = total_awal
            diskon_info = "-"

        return {
            "nama": menu[jenis][kode]['nama'],
            "jumlah": jumlah,
            "total": total,
            "diskon": diskon_info
        }
    except ValueError:
        print("Masukkan angka yang valid!")
        return pilih_menu(jenis)

def cetak_struk(data):
    print(Warna.KUNING,"\n" + "="*30)
    print(f"         STRUK PEMBELIAN        ")
    print("="*30)
    print(f"Nama    : {data['nama_pembeli']}")
    print(f"Kelas   : {data['kelas']}")
    print(f"Jurusan : {data['jurusan']}")
    print("-"*30)
    print("Pesanan:")

    m = data['pemesanan']['makanan']
    n = data['pemesanan']['minuman']

    if m['jumlah'] > 0:
        harga_m = m['total'] / m['jumlah']
        print(f"  {m['nama']} x{m['jumlah']} = {rupiah(m['total'])} (diskon: {m['diskon']})")
    if n['jumlah'] > 0:
        harga_n = n['total'] / n['jumlah']
        print(f"  {n['nama']} x{n['jumlah']} = {rupiah(n['total'])} (diskon: {n['diskon']})")

    print("-"*30)
    print(f"Total Bayar   : {rupiah(data['total_bayar'])}")
    print(f"Uang Diterima : {rupiah(data['uang_dibayar'])}")
    print(f"Kembalian     : {rupiah(data['kembalian'])}")
    print("="*30)
    print("Terima Kasih, Selamat Menikmati")
    print("="*30 + "\n",Warna.DEFAULT)
def main():
    ulang = 'y'
    while ulang == 'y':

        print("\n======= Data Pembeli Kantin SMK N 3 METRO =======")
        nama = input("Nama pembeli : ")
        kelas = input("Kelas        : ")
        jurusan = input("Jurusan      : ")

        pesanan_makanan = pilih_menu("makanan")
        pesanan_minuman = pilih_menu("minuman")

        total_bayar = int(pesanan_makanan["total"] + pesanan_minuman["total"])
        print(f"\nTotal yang harus dibayar: {rupiah(total_bayar)}")

        while True:
            try:
                uang = int(input("Masukkan uang: "))
                break
            except ValueError:
                print("Masukkan angka yang valid.")

        kembalian, uang_dibayar = uangKembali(uang, total_bayar)

        data_pembelian = {
            "nama_pembeli": nama,
            "kelas": kelas,
            "jurusan": jurusan,
            "pemesanan": {
                "makanan": pesanan_makanan,
                "minuman": pesanan_minuman
            },
            "total_bayar": total_bayar,
            "uang_dibayar": uang_dibayar,
            "kembalian": kembalian
        }

        # Simpan data ke file JSON
        try:
            with open("data_pembeli.json", "a") as file:
                file.write(json.dumps(data_pembelian, indent=4))
                file.write(",\n")
            print("✅ Data berhasil disimpan ke 'data_pembeli.json'")
        except Exception as e:
            print("❌ Gagal menyimpan data:", e)

        cetak_struk(data_pembelian)
        ulang = input("order lagi? (y/n): ").lower()

if __name__ == "__main__":
    main()
