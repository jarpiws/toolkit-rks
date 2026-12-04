# Nama : Zahra Rizky Fajar Nugrahani
# NIM : 4332611033
# Kelas : 1B Malam

import hashlib
import os

# Menentukan folder tempat file .py ini berada
FOLDER_SKRIP = os.path.dirname(os.path.abspath(__file__))

def path_berkas(nama_berkas):
    return os.path.join(FOLDER_SKRIP, nama_berkas)

# Fungsi hash berkas dari Pekan IX
def hitung_sha256(lokasi_berkas):
    with open(lokasi_berkas, "rb") as f:
        data = f.read()
    return hashlib.sha256(data).hexdigest()[:16]

# Soal 3: Menangani berkas yang tidak ada saat memuat data (ports.txt)
# selesai pekan x
def muat_ports(nama_berkas="ports.txt"):
    daftar_port = []
    lokasi = path_berkas(nama_berkas)
    try:
        with open(lokasi, "r", encoding="utf-8") as f:
            for baris in f:
                teks = baris.strip()
                if teks.isdigit():
                    daftar_port.append(int(teks))
    except FileNotFoundError:
        print(f"{nama_berkas} tidak ada, mulai dengan data kosong.")
    return daftar_port

# Soal 1: Fungsi baru untuk cek integritas berkas
def cek_integritas_berkas():
    nama_berkas = input("Nama berkas: ").strip()
    lokasi_berkas = path_berkas(nama_berkas)
    
    if not os.path.exists(lokasi_berkas):
        print(f"Berkas {nama_berkas} tidak ditemukan.")
        return

    nama_baseline = f"baseline-{nama_berkas}"
    lokasi_baseline = path_berkas(nama_baseline)
    hash_sekarang = hitung_sha256(lokasi_berkas)

    # Tanpa baseline -> simpan; Ada -> bandingkan
    if not os.path.exists(lokasi_baseline):
        with open(lokasi_baseline, "w", encoding="utf-8") as f:
            f.write(hash_sekarang)
        print(f"Baseline disimpan ke {nama_baseline}")
    else:
        with open(lokasi_baseline, "r", encoding="utf-8") as f:
            hash_tersimpan = f.read().strip()
        
        if hash_sekarang == hash_tersimpan:
            print(f"AMAN: {nama_berkas} tidak berubah.")
        else:
            print(f"PERINGATAN: {nama_berkas} telah berubah!")

# Program Utama Menu CLI
def main():
    # Memuat data awal saat program berjalan (Soal 3)
    ports = muat_ports("ports.txt")

    while True:
        print("\n=== MENU TOOLKIT RKS ===")
        print("1. Cek daftar port")
        print("2. Tambah port ke ports.txt")
        print("3. Cek integritas berkas")
        print("0. Keluar")
        
        pilihan = input("Pilih [1/2/3/0]: ").strip()

        if pilihan == "1":
            if not ports:
                print("Belum ada port untuk dicek.")
            else:
                print("Daftar port aktif:", ports)
                for p in ports:
                    status = "Valid (1-65535)" if 1 <= p <= 65535 else "Tidak Valid"
                    print(f"- Port {p}: {status}")

        elif pilihan == "2":
            port_baru = input("Masukkan nomor port baru: ").strip()
            if port_baru.isdigit() and 1 <= int(port_baru) <= 65535:
                angka = int(port_baru)
                ports.append(angka)
                with open(path_berkas("ports.txt"), "a", encoding="utf-8") as f:
                    f.write(f"{angka}\n")
                print(f"Port {angka} berhasil ditambahkan.")
            else:
                print("Input tidak valid. Masukkan angka 1 - 65535.")

        # Soal 1: Pilihan menu 3 menggunakan elif
        elif pilihan == "3":
            cek_integritas_berkas()

        elif pilihan == "0":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid, silakan pilih 1, 2, 3, atau 0.")

if __name__ == "__main__":
    main()