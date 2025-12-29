import os

def input_nilai(var):
    """Meminta input berupa angka (integer) dan menangani error jika input non-angka."""
    while True :
        try :
            nilai = input(f"Masukan {var} (Angka): ")
            if not nilai.isnumeric() or int(nilai) <= 0:
                print("Input harus berupa angka positif.")
                continue
            return int(nilai)
        except ValueError:
            print("Input harus berupa angka")
            continue

def data_user():
    """Mengumpulkan semua data buku dari input pengguna."""
    judul = input("Masukan Judul Buku: ")
    penulis = input("Penulis: ")
    isbn = input_nilai("ISBN") 
    stok = input_nilai("Stok")
    return judul, penulis, isbn, stok

class data_buku :
    """Kelas untuk merepresentasikan satu entitas data buku."""
    def __init__(self,Judul,Penulis,ISBN,Stok):
        self.judul = Judul
        self.penulis = Penulis
        self.isbn = ISBN
        self.stok = Stok

buku = {} 
pinjaman = {} 

def tabel():
    """Mencetak data buku yang ada dalam format tabel."""
    print("-----------------------------------------------------------------------------------------------------")
    print("| %-50s | %-20s | %13s | %5s | "%("Judul", "Penulis", "ISBN", "Stok"))
    print("-----------------------------------------------------------------------------------------------------")
    if not buku:
        print("| %-97s |" % "Daftar buku kosong.")
    else:
        for isbn_key in buku :
            data = buku[isbn_key]
            print("| %-50s | %-20s | %13s | %5s | "%(data.judul, data.penulis, data.isbn, data.stok))
    print("-----------------------------------------------------------------------------------------------------")

def tabel_pinjaman():
    """Mencetak daftar pinjaman yang sedang aktif."""
    print("\n------------------------------------------------------------------")
    print("| %-15s | %-13s | %-30s | %-5s | "%("Peminjam", "ISBN", "Judul Buku", "Jml"))
    print("------------------------------------------------------------------")
    if not pinjaman:
        print("| %-65s |" % "Tidak ada buku yang sedang dipinjam.")
    else:
        for key in pinjaman:
            data = pinjaman[key]
            isbn = int(data[1])
            judul_buku = buku.get(isbn, data[2])
            print("| %-15s | %-13s | %-30s | %-5s | "%(data[0], data[1], judul_buku.judul, data[2]))
    print("------------------------------------------------------------------")

def input_data():
    """Mengambil input data buku baru dari pengguna dan menyimpannya."""
    print("--- Input Buku Baru ---")
    judul,penulis,isbn,stok = data_user() 
    
    if isbn in buku:
        print(f"Buku dengan ISBN {isbn} sudah ada. Stok diperbarui.")
        buku[isbn].stok += stok
    else:
        buku[isbn] = data_buku(judul, penulis, isbn, stok)
        print(f"Buku '{judul}' berhasil ditambahkan!")
        
    print("Tekan Enter untuk lanjut...")
    input()

def meminjam_buku():
    """Logika untuk memproses peminjaman buku."""
    print("--- Peminjaman Buku ---")
    
    while True:
        try:
            isbn_pinjam = int(input("Masukkan ISBN buku yang akan dipinjam: "))
            if isbn_pinjam not in buku:
                print("ISBN tidak ditemukan dalam daftar buku. Coba lagi.")
                break
            
            peminjam = input("Masukkan Nama Peminjam: ")
            if not peminjam:
                print("Nama peminjam tidak boleh kosong.")
                continue
                
            jumlah = input_nilai("Jumlah buku yang dipinjam")
            
            buku_ada = buku[isbn_pinjam]
            
            if jumlah > buku_ada.stok:
                print(f"Stok tidak mencukupi. Stok tersedia: {buku_ada.stok}")
                
            else:
                buku_ada.stok -= jumlah
                
                key_pinjaman = f"{isbn_pinjam}_{peminjam}"
                if key_pinjaman in pinjaman:
                    pinjaman[key_pinjaman][2] += jumlah
                else:
                    pinjaman[key_pinjaman] = [peminjam, str(isbn_pinjam), jumlah]
                
                print(f"\nBerhasil meminjam {jumlah} x '{buku_ada.judul}' untuk {peminjam}.")
                break
                
        except ValueError:
            print("Input tidak valid.")
            
    print("Tekan Enter untuk lanjut...")
    input()


def mengembalikan_buku():
    """Logika untuk memproses pengembalian buku."""
    print("--- Pengembalian Buku ---")
    tabel_pinjaman()
    
    while True:
        try:
            isbn_kembali = int(input("\nMasukkan ISBN buku yang dikembalikan: "))
            peminjam = input("Masukkan Nama Peminjam: ")
            
            key_pinjaman = f"{isbn_kembali}_{peminjam}"
            
            if key_pinjaman not in pinjaman:
                print("Pinjaman tidak ditemukan. Pastikan ISBN dan Nama Peminjam benar.")
                continue
                
            jumlah_dipinjam = pinjaman[key_pinjaman][2]
            
            jumlah_kembali = input_nilai(f"Jumlah yang dikembalikan (Max {jumlah_dipinjam})")
            
            if jumlah_kembali > jumlah_dipinjam:
                print(f"Jumlah pengembalian melebihi jumlah yang dipinjam ({jumlah_dipinjam}).")
            elif isbn_kembali not in buku:
                 print("Buku ini sudah tidak ada dalam daftar utama (error data). Stok tidak bisa dikembalikan.")
                 break
            else:
                buku[isbn_kembali].stok += jumlah_kembali
                
                pinjaman[key_pinjaman][2] -= jumlah_kembali
                
                if pinjaman[key_pinjaman][2] <= 0:
                    del pinjaman[key_pinjaman]
                    print("Catatan pinjaman telah ditutup.")
                
                print(f"\nBerhasil mengembalikan {jumlah_kembali} x '{buku[isbn_kembali].judul}'.")
                break
                
        except ValueError:
            print("Input tidak valid.")
            
    print("Tekan Enter untuk lanjut...")
    input()

def hapus():
    """Logika untuk menghapus buku berdasarkan ISBN."""
    print("--- Menghapus Buku ---")
    
    while True:
        try:
            seri_str = input("Masukan ISBN buku yang akan dihapus: ")
            if not seri_str.isnumeric():
                print("ISBN harus berupa angka.")
                continue
            seri = int(seri_str)

            if seri in buku:
                if buku[seri].stok > 0:
                    pinjaman_aktif = False
                    for key in pinjaman:
                        if key.startswith(f"{seri}_"):
                            pinjaman_aktif = True
                            break
                            
                    if pinjaman_aktif:
                        print(f"Gagal menghapus! Buku '{buku[seri].judul}' masih dalam proses peminjaman.")
                    else:
                        del buku[seri]
                        print(f"Buku dengan ISBN {seri} berhasil dihapus.")
                else:
                    del buku[seri]
                    print(f"Buku dengan ISBN {seri} berhasil dihapus.")
                break
            else:
                print("ISBN Tidak ada dalam perpustakaan.")
                break
        except Exception as e:
            print(f"Terjadi kesalahan saat menghapus: {e}")
            break
            
    print("Tekan enter untuk lanjut...",end="")
    input()

def menu_transaksi():
    """Menu khusus untuk transaksi peminjaman dan pengembalian."""
    while True:
        os.system("cls")
        tabel() 
        print("\n=== Menu Transaksi ===")
        print("A. Pinjam Buku")
        print("B. Kembalikan Buku")
        print("C. Lihat Daftar Pinjaman")
        print("D. Kembali ke Menu Utama")
        print(">> ", end=" ")
        
        pilihan = input().lower()
        os.system("cls")
        
        match pilihan:
            case 'a':
                tabel()
                meminjam_buku()
            case 'b':
                mengembalikan_buku()
            case 'c':
                tabel_pinjaman()
                print("Tekan Enter untuk lanjut...")
                input()
            case 'd':
                break
            case _:
                print("Pilihan Tidak Valid!!! Tekan Enter Untuk Lanjut...")
                input()

def home():
    """Fungsi utama program (menu)."""
    while True:
        os.system("cls")
        tabel()
        
        print("\n=== Menu Utama ===")
        print("A. Input Buku Baru")
        print("B. Transaksi Pinjaman (Pinjam/Kembalikan)")
        print("C. Lihat Daftar Pinjaman")
        print("D. Hapus Data")
        print("E. Keluar")
        print(">> ", end=" ")
        pengguna = input().lower()

        match pengguna:
            case "a" :
                input_data()
            case "b" :
                menu_transaksi()
            case "c" :
                os.system("cls")
                tabel_pinjaman()
                print("Tekan Enter untuk lanjut...")
                input()
            case 'd' :
                hapus()
            case "e" :
                try:
                    with open("Pencatat_Buku.csv", "w") as file:
                        for isbn_key in buku :
                            data = buku[isbn_key]
                            file.write(f"{data.judul},{data.penulis},{data.isbn},{data.stok}\n")
                            
                    with open("Pencatat_Pinjaman.csv", "w") as file_pinjam:
                        for key, data in pinjaman.items():
                            file_pinjam.write(f"{data[0]},{data[1]},{data[2]}\n")

                    print("\nData buku dan pinjaman berhasil disimpan\nEnter untuk selesai...")
                    input()
                    break
                except ValueError:
                    break 
            case _:
                print("Pilihan Tidak Valid!!!\nTekan Enter Untuk Lanjut...")
                input()


try:
    with open("Pencatat_Buku.csv", "r") as file:
        for line in file:
            parts = line.strip().split(',')
            if len(parts) == 4:
                judul, penulis, isbn_str, stok_str = parts[0], parts[1], parts[2], parts[3]
                try:
                    isbn = int(isbn_str)
                    stok = int(stok_str)
                    buku[isbn] = data_buku(judul, penulis, isbn, stok) 
                except ValueError:
                    continue 
except FileNotFoundError:
    pass

try:
    with open("Pencatat_Pinjaman.csv", "r") as file_pinjam:
        for line in file_pinjam:
            parts = line.strip().split(',')
            if len(parts) == 3:
                nama, isbn_str, jumlah_str = parts
                try:
                    isbn = int(isbn_str)
                    jumlah = int(jumlah_str)
                    key_pinjaman = f"{isbn}_{nama}"
                    pinjaman[key_pinjaman] = [nama, isbn_str, jumlah]
                except ValueError:
                    continue
except FileNotFoundError:
    pass

os.system("cls")
print("+-------------------------------------------+")
print(" |                                         | ")
print("|           Program Perpustakaan            |")
print(" |    By RaimundusIlmuEleison L0225029     | ")
print("|                                           |")
print("+-------------------------------------------+")
print()
print("Tekan enter untuk lanjut...",end="")
input()
home()
os.system("cls")
print("===== Program Selesai =====")
