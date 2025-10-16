import json
from datetime import datetime, timedelta

def rupiah(uang):
        hasil = f"{uang:,}".replace(',' , '.')
        return hasil

class Warna:
    HIJAU = "\033[92m"
    MERAH = "\033[91m"
    KUNING = "\033[93m"
    UNGU = "\033[95m"
    DEFAULT = "\033[0m"

def uangKembali(uangMasuk, totbayar):
    uang_tambahan = 0
    kembalian = uangMasuk - totbayar
    kembalian_tam = 0
    uangTotal = uangMasuk
    if kembalian > 0:
        kembalian_tam = kembalian
        print(Warna.HIJAU,"✅Pembayaran berhasil.",Warna.DEFAULT)
        print(f"Kembalian anda adalah {rupiah(kembalian_tam)}")
    elif kembalian == 0:
        print(Warna.HIJAU,"✅Pembayaran berhasil.",Warna.DEFAULT)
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
        print(Warna.HIJAU,"✅Pembayaran berhasil.",Warna.DEFAULT)
        if kembalian_tam > 0:
            print(f"Kembalian anda: {rupiah(kembalian_tam)}")
        else:
            print("Uang anda pas.")
    return kembalian_tam, uangTotal

lanjut_prog = 'y'

while lanjut_prog == 'y':
        
    

    # ---------------------------- INPUT DATA ----------------------------

    print("---------------------------------------------------------")
    print('------------ Welcome to kantin SMKN 3 Metro -------------')
    print("---------------------------------------------------------")

    # Validasi nama
    while True:
        nama = input('Masukkan nama pembeli : ').strip()
        if nama: break
        print("Nama tidak boleh kosong!")

    # Validasi kelas
    while True:
        kelas = input("Masukkan kelas anda   : ").strip()
        if kelas: break
        print("Kelas tidak boleh kosong!")

    # Validasi jurusan
    while True:
        jurusan = input("Masukkan jurusan anda : ").strip()
        if jurusan: break
        print("Jurusan tidak boleh kosong!")

    print("------------------------------------------------------------\n")

    # ---------------------------- MENU ----------------------------

    print(Warna.UNGU,"------------- Data macam - macam Jajanan -------------")
    print("""
    ========= MENU MAKANAN =========
    1. Nasi Goreng       - Rp12.000
    2. Bakso             - Rp10.000
    3. Mie Ayam          - Rp11.000
    4. Soto              - Rp13.000

    ========= MENU MINUMAN =========
    1. Es Teh            - Rp3.000
    2. Es Jeruk          - Rp4.000
    3. Kopi              - Rp5.000
    4. Air Mineral       - Rp2.500

    # Selain menu di atas, silakan lihat display makanan.
    """,Warna.DEFAULT)

    # ------------------------ INISIALISASI ------------------------
    nama_makanan = '-'
    nama_minuman = '-'
    bayar_makan = 0
    bayar_minum = 0
    sekarang = datetime.now()

    # ------------------------ PESAN MAKANAN ------------------------
    while True:
        pesan = input("Mau pesan makan? (y/n): ").strip().lower()
        if pesan in ['y', 'n']: break
        print(Warna.MERAH, "Input harus 'y' atau 'n'!", Warna.DEFAULT)

    menu_makanan = {
        "nasi goreng": 12000,
        "bakso": 10000,
        "mie ayam": 11000,
        "soto": 13000
    }

    if pesan == 'y':
        nama_makanan = input("\nMasukkan nama makanan : ").strip().lower()
        harga_makanan = 0

        if nama_makanan in menu_makanan:
            harga_makanan = menu_makanan[nama_makanan]
            print("------------------------------------------------------------")


            while True:  
                while True:
                    try:
                        user_inputHarga = int(input("Masukkan harga: "))
                        break
                    except ValueError:
                        print(Warna.MERAH, "Masukkan angka yang valid!", Warna.DEFAULT)

                if user_inputHarga < harga_makanan:
                    print(Warna.MERAH, "Wah mau nipu!!", Warna.DEFAULT)
                    while True:
                        lanjut = input("Nih kukasih kesempatan lagi, Tapi jangan nipu ya? (y/n): ").strip().lower()
                        if lanjut in ['y', 'n']:
                            break
                        print(Warna.MERAH, "Input harus 'y' atau 'n'!", Warna.DEFAULT)
                    if lanjut == 'y':
                        continue  
                    else:
                        exit()    
                
                if user_inputHarga > harga_makanan:
                    print(Warna.KUNING, "Walaupun rejeki tapi saya jujur,harga anda terlalu tinggi", Warna.DEFAULT)
                    while True:
                        lanjut = input("Nih kukasih kesempatan lagi (y/n): ").strip().lower()
                        if lanjut in ['y', 'n']:
                            break
                        print(Warna.MERAH, "Input harus 'y' atau 'n'!", Warna.DEFAULT)
                    if lanjut == 'y':
                        continue 
                    else:
                        exit()    
                else:
                    print(f"Harga {nama_makanan.title()}: Rp{rupiah(harga_makanan)} {Warna.KUNING}(Harga sesuai){Warna.DEFAULT}")
                    print("------------------------------------------------------------")
                    break

        else:
            while True:
                try:
                    harga_makanan = int(input("Masukkan harga makanan: "))
                    if harga_makanan > 0:
                        break
                    else:
                        print(Warna.MERAH, "Harga harus lebih dari 0.", Warna.DEFAULT)
                except ValueError:
                    print(Warna.MERAH, "Masukkan angka yang valid!", Warna.DEFAULT)

        while True:
            try:
                jml_makanan = int(input("Masukkan jumlah makanan : "))
                if jml_makanan > 0:
                    break
                else:
                    print(Warna.MERAH, "Jumlah harus lebih dari 0.", Warna.DEFAULT)
            except ValueError:
                print(Warna.MERAH,"Masukkan angka yang valid!", Warna.DEFAULT)

        bayar_makan = harga_makanan * jml_makanan
        nama_makanan = f"{nama_makanan.title()} x{jml_makanan} (Rp{rupiah(harga_makanan)} /pcs)"
        print(f"Total harga makanan: {Warna.KUNING}Rp{rupiah(bayar_makan)}{Warna.DEFAULT}")
    else:
        print(Warna.KUNING, "Tidak ada pemesanan makanan", Warna.DEFAULT)

    print("------------------------------------------------------------")

    # ------------------------ PESAN MINUMAN ------------------------
    while True:
        pesan = input("Mau pesan minum? (y/n): ").strip().lower()
        if pesan in ['y', 'n']: break
        print(Warna.MERAH, "Input harus 'y' atau 'n'!", Warna.DEFAULT)

    menu_minuman = {
        "es teh": 3000,
        "es jeruk": 4000,
        "kopi": 5000,
        "air mineral": 2500
    }

    ...

    if pesan == 'y':
        nama_minuman = input("\nMasukkan nama minuman : ").strip().lower()
        harga_minuman = 0

        if nama_minuman in menu_minuman:
            harga_minuman = menu_minuman[nama_minuman]
            print("------------------------------------------------------------")

            while True: 
                while True:
                    try:
                        user_inputHarga = int(input("Masukkan harga: "))
                        break
                    except ValueError:
                        print(Warna.MERAH, "Masukkan angka yang valid!", Warna.DEFAULT)

                if user_inputHarga < harga_minuman:
                    print(Warna.MERAH, "Wah mau nipu!!", Warna.DEFAULT)
                    while True:
                        lanjut = input("Nih kukasih kesempatan lagi, Tapi jangan nipu ya? (y/n): ").strip().lower()
                        if lanjut in ['y', 'n']:
                            break
                        print(Warna.MERAH, "Input harus 'y' atau 'n'!", Warna.DEFAULT)
                    if lanjut == 'y':
                        continue 
                    else:
                        exit()    

                if user_inputHarga > harga_minuman:
                    print(Warna.KUNING, "Walaupun rejeki tapi saya jujur,harga anda terlalu tinggi", Warna.DEFAULT)
                    while True:
                        lanjut = input("Nih kukasih kesempatan lagi (y/n): ").strip().lower()
                        if lanjut in ['y', 'n']:
                            break
                        print(Warna.MERAH, "Input harus 'y' atau 'n'!", Warna.DEFAULT)
                    if lanjut == 'y':
                        continue 
                    else:
                        exit()    

                else:
                    print(f"Harga {nama_minuman.title()}: Rp{rupiah(harga_minuman)} {Warna.KUNING}(Harga sesuai){Warna.DEFAULT}")
                    print("------------------------------------------------------------")
                    break  

        else:
            while True:
                try:
                    harga_minuman = int(input("Masukkan harga minuman: "))
                    if harga_minuman > 0:
                        break
                    else:
                        print(Warna.MERAH, "Harga harus lebih dari 0.", Warna.DEFAULT)
                except ValueError:
                    print(Warna.MERAH, "Masukkan angka yang valid!", Warna.DEFAULT)

        while True:
            try:
                jml_minuman = int(input("Masukkan jumlah minuman : "))
                if jml_minuman > 0:
                    break
                else:
                    print(Warna.MERAH, "Jumlah harus lebih dari 0.", Warna.DEFAULT)
            except ValueError:
                print(Warna.MERAH, "Masukkan angka yang valid!", Warna.DEFAULT)

        bayar_minum = harga_minuman * jml_minuman
        nama_minuman = f"{nama_minuman.title()} x{jml_minuman} (Rp{rupiah(harga_minuman)} /pcs)"
        print(f"Total harga minuman: {Warna.KUNING}Rp{rupiah(bayar_minum)}{Warna.DEFAULT}")
    else:
        print(Warna.KUNING, "Tidak ada pemesanan minuman", Warna.DEFAULT)

    print("------------------------------------------------------------")


    # ------------------------ PEMBAYARAN ------------------------

    print("------------------------------------------------------------")

    totbaya = bayar_makan + bayar_minum
    metode = '-'
    uang_dibayar = 0
    kembalian = 0
    kartu_pelajar = '-'
    batas_bayar = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")

    if totbaya > 0:
        # Metode pembayaran
        while True:
            print("""
    ========= Metode Pembayaran =========
    1. Cash            
    2. Hutang
    3. Transfer(Belum tersedia)        
    """)
            metode_pembayaran = input("Pilih metode pembayaran (1/2): ").strip()
            if metode_pembayaran == "1":
                metode = "Cash"
                break
            elif metode_pembayaran == "2":
                metode = "Hutang"
                kartu_pelajar = input(f"\n{Warna.KUNING}Silakan masukkan nomor kartu pelajar anda: \n {Warna.DEFAULT}")
                print(f"\n{Warna.KUNING}Silakan lunasi sebelum {batas_bayar}.\n{Warna.DEFAULT}")
                print(Warna.KUNING,"\nAtau kelasmu diparani.\n",Warna.DEFAULT)
                while True:
                    try:
                        setuju = input("setuju atau ga (y/n): ").strip().lower()
                        if setuju in ['y','n']:
                            break
                        else:
                            print(Warna.MERAH, "hanya y / n", Warna.DEFAULT)
                    except ValueError:
                        print(Warna.MERAH, "masukan sesuai perintah", Warna.DEFAULT)
                if setuju == 'n':
                    kartu_pelajar = '-'

                    continue
                break
            else:
                print(Warna.MERAH," Pilihan tidak valid. Silakan pilih 1 atau 2.\n",Warna.DEFAULT)
        
        if metode != "Hutang":     
            print(f"Uang yang harus dibayar: {Warna.KUNING}{rupiah(totbaya)}{Warna.DEFAULT}")
            while True:
                try:
                    uang = int(input("Masukkan uang: "))
                    if uang > 0:
                        break
                    else:
                        print(Warna.MERAH,"Uang harus lebih dari 0.",Warna.DEFAULT)
                except ValueError:
                    print(Warna.MERAH,"Masukkan angka yang valid!",Warna.DEFAULT)

            kembalian, uang_dibayar = uangKembali(uang, totbaya)

    # ------------------------ STRUK ------------------------
    if metode == 'Hutang':
        data_pembelian = {
        "waktu": sekarang.strftime("%Y-%m-%d %H:%M:%S"),
        "nama_pembeli": nama,
        "kelas": kelas,
        "jurusan": jurusan,
        "kartu_pelajar": kartu_pelajar,
        "Metode": metode,
        "batas_waktu":  batas_bayar,
        "pemesanan": {
            "makanan": nama_makanan,
            "minuman": nama_minuman
        },
        "total_bayar": totbaya,
        "uang_dibayar": uang_dibayar,
        "kembalian": kembalian
        }
    else:
        data_pembelian = {
            "waktu": sekarang.strftime("%Y-%m-%d %H:%M:%S"),
            "nama_pembeli": nama,
            "kelas": kelas,
            "jurusan": jurusan,
            "kartu_pelajar": kartu_pelajar,
            "Metode": metode,
            "pemesanan": {
                "makanan": nama_makanan,
                "minuman": nama_minuman
            },
            "total_bayar": totbaya,
            "uang_dibayar": uang_dibayar,
            "kembalian": kembalian
        }

    def cetak_struk(data):
        print(Warna.KUNING, "\n" + "="*30)
        print(f"         STRUK PEMBELIAN        ")
        print("="*30)
        print(f"Waktu       : {data['waktu']}")
        print("="*30)
        print(f"Nama        : {data['nama_pembeli']}")
        print(f"Kelas       : {data['kelas']}")
        print(f"Jurusan     : {data['jurusan']}")
        print(f"No_kartu    : {data['kartu_pelajar']}")
        print(f"Metode      : {data['Metode']}")
        if metode == 'Hutang':
            print(f"Batas waktu :  {data['batas_waktu']}")
        print("-"*30)
        print("Pesanan:")
        print(f"  Makanan : {data['pemesanan']['makanan'] if data['pemesanan']['makanan'] != '-' else 'Tidak ada'}")
        print(f"  Minuman : {data['pemesanan']['minuman'] if data['pemesanan']['minuman'] != '-' else 'Tidak ada'}")
        print("-"*30)
        print(f"Total Bayar   : Rp{rupiah(data['total_bayar'])}")
        print(f"Uang Dibayar : Rp{rupiah(data['uang_dibayar'])}")
        print(f"Kembalian     : Rp{rupiah(data['kembalian'])}")
        print("="*30)
        print("Terima Kasih, Silahkan kembali lagi")
        print("="*30 + "\n", Warna.DEFAULT)

    cetak_struk(data_pembelian)

    # ------------------------ SIMPAN DATA ------------------------

    try:
        with open("data_pembeli.json", "a") as file:
            file.write(json.dumps(data_pembelian, indent=4))
            file.write(",\n")
        print(Warna.HIJAU,"✅ Data berhasil disimpan ke 'data_pembeli.json'", Warna.DEFAULT)
    except Exception as e:
        print("❌ Gagal menyimpan data:", e)

    while True:
        lanjut_prog = input("Order lagi? (y/n): ").strip().lower()
        if lanjut_prog in ['y', 'n']:
            break
        print("Input harus 'y' atau 'n'.")
