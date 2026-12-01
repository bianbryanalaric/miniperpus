# PERPUSMINI - Aplikasi Perpustakaan Mini
KAPASITAS = 10
daftar_buku = []
id_berikutnya = 1

def cari_buku(id_buku):
    for i, buku in enumerate(daftar_buku):
        if buku["id"] == id_buku:
            return i
    return -1

def input_id():
    try:
        return int(input("Masukkan ID buku: "))
    except ValueError:
        print("ID harus berupa angka.")
        return None

def tambah_buku():
    global id_berikutnya
    if len(daftar_buku) >= KAPASITAS:
        print("Kapasitas penuh. Maksimal 10 buku."); return
    judul = input("Judul buku: ").strip()
    penulis = input("Nama penulis: ").strip()
    if not judul or not penulis:
        print("Judul dan penulis tidak boleh kosong."); return
    daftar_buku.append({"id": id_berikutnya, "judul": judul,
                        "penulis": penulis, "status": "Tersedia"})
    print(f"Buku berhasil ditambahkan. ID: {id_berikutnya}")
    id_berikutnya += 1

def tampilkan_buku():
    if not daftar_buku:
        print("Belum ada data buku."); return
    print("\\nID | JUDUL | PENULIS | STATUS")
    for b in daftar_buku:
        print(f'{b["id"]} | {b["judul"]} | {b["penulis"]} | {b["status"]}')

def ubah_buku():
    id_buku = input_id()
    if id_buku is None: return
    i = cari_buku(id_buku)
    if i == -1:
        print("Buku tidak ditemukan."); return
    judul = input("Judul baru: ").strip()
    penulis = input("Penulis baru: ").strip()
    if not judul or not penulis:
        print("Data tidak boleh kosong."); return
    daftar_buku[i]["judul"] = judul
    daftar_buku[i]["penulis"] = penulis
    print("Data diubah. Status buku tetap.")

def hapus_buku():
    id_buku = input_id()
    if id_buku is None: return
    i = cari_buku(id_buku)
    if i == -1: print("Buku tidak ditemukan.")
    elif daftar_buku[i]["status"] == "Dipinjam":
        print("Buku Dipinjam tidak boleh dihapus.")
    else:
        daftar_buku.pop(i); print("Buku berhasil dihapus.")

def pinjam_buku():
    id_buku = input_id()
    if id_buku is None: return
    i = cari_buku(id_buku)
    if i == -1: print("Buku tidak ditemukan.")
    elif daftar_buku[i]["status"] == "Dipinjam":
        print("Buku sedang dipinjam.")
    else:
        daftar_buku[i]["status"] = "Dipinjam"
        print("Peminjaman berhasil.")

def kembalikan_buku():
    id_buku = input_id()
    if id_buku is None: return
    i = cari_buku(id_buku)
    if i == -1: print("Buku tidak ditemukan.")
    elif daftar_buku[i]["status"] == "Tersedia":
        print("Buku tidak sedang dipinjam.")
    else:
        daftar_buku[i]["status"] = "Tersedia"
        print("Pengembalian berhasil.")

def main():
    while True:
        print("\\n===== PERPUSMINI =====")
        print("1 Tambah | 2 Tampilkan | 3 Ubah | 4 Hapus")
        print("5 Pinjam | 6 Kembalikan | 0 Keluar")
        p = input("Pilih menu: ").strip()
        if p == "1": tambah_buku()
        elif p == "2": tampilkan_buku()
        elif p == "3": ubah_buku()
        elif p == "4": hapus_buku()
        elif p == "5": pinjam_buku()
        elif p == "6": kembalikan_buku()
        elif p == "0":
            print("Terima kasih telah menggunakan PerpusMini."); break
        else: print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()
