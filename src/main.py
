KAPASITAS = 10
daftar_buku = []
nomor_berikutnya = 1


def cari_buku(nomor):
    for i in range(len(daftar_buku)):
        if daftar_buku[i]["nomor"] == nomor:
            return i
    return -1


def input_angka(pesan):
    while True:
        try:
            angka = int(input(pesan))
            return angka
        except ValueError:
            print("Masukkan angka yang benar!")


def tambah_buku():
    global nomor_berikutnya

    if len(daftar_buku) >= KAPASITAS:
        print("Kapasitas buku sudah penuh!")
        return

    judul = input("Masukkan judul buku: ")
    penulis = input("Masukkan nama penulis: ")

    if judul == "" or penulis == "":
        print("Judul dan penulis tidak boleh kosong!")
        return

    buku = {
        "nomor": nomor_berikutnya,
        "judul": judul,
        "penulis": penulis,
        "status": "Tersedia"
    }

    daftar_buku.append(buku)

    print("Buku berhasil ditambahkan!")
    print("Nomor buku:", nomor_berikutnya)

    nomor_berikutnya += 1


def tampilkan_buku():
    if len(daftar_buku) == 0:
        print("Belum ada data buku.")
        return

    print("\n========== DAFTAR BUKU ==========")

    for buku in daftar_buku:
        print("Nomor   :", buku["nomor"])
        print("Judul   :", buku["judul"])
        print("Penulis :", buku["penulis"])
        print("Status  :", buku["status"])
        print("---------------------------------")


def ubah_buku():
    nomor = input_angka("Masukkan nomor buku: ")
    posisi = cari_buku(nomor)

    if posisi == -1:
        print("Buku tidak ditemukan!")
        return

    judul_baru = input("Masukkan judul baru: ")
    penulis_baru = input("Masukkan penulis baru: ")

    if judul_baru == "" or penulis_baru == "":
        print("Data tidak boleh kosong!")
        return

    daftar_buku[posisi]["judul"] = judul_baru
    daftar_buku[posisi]["penulis"] = penulis_baru

    print("Data buku berhasil diubah!")
    print("Status buku tetap sama.")


def hapus_buku():
    nomor = input_angka("Masukkan nomor buku: ")
    posisi = cari_buku(nomor)

    if posisi == -1:
        print("Buku tidak ditemukan!")

    elif daftar_buku[posisi]["status"] == "Dipinjam":
        print("Buku sedang dipinjam, tidak bisa dihapus!")

    else:
        del daftar_buku[posisi]
        print("Buku berhasil dihapus!")


def pinjam_buku():
    nomor = input_angka("Masukkan nomor buku: ")
    posisi = cari_buku(nomor)

    if posisi == -1:
        print("Buku tidak ditemukan!")

    elif daftar_buku[posisi]["status"] == "Dipinjam":
        print("Buku sedang dipinjam!")

    else:
        daftar_buku[posisi]["status"] = "Dipinjam"
        print("Buku berhasil dipinjam!")


def kembalikan_buku():
    nomor = input_angka("Masukkan nomor buku: ")
    posisi = cari_buku(nomor)

    if posisi == -1:
        print("Buku tidak ditemukan!")

    elif daftar_buku[posisi]["status"] == "Tersedia":
        print("Buku tidak sedang dipinjam!")

    else:
        daftar_buku[posisi]["status"] = "Tersedia"
        print("Buku berhasil dikembalikan!")


def tampilkan_menu():
    print("\n========== PERPUSMINI ==========")
    print("1. Tambah Data Buku")
    print("2. Tampilkan Data Buku")
    print("3. Ubah Data Buku")
    print("4. Hapus Data Buku")
    print("5. Pinjam Buku")
    print("6. Kembalikan Buku")
    print("0. Keluar")
    print("================================")


def main():
    while True:
        tampilkan_menu()
        pilihan = input_angka("Pilih menu: ")

        if pilihan == 1:
            tambah_buku()
        elif pilihan == 2:
            tampilkan_buku()
        elif pilihan == 3:
            ubah_buku()
        elif pilihan == 4:
            hapus_buku()
        elif pilihan == 5:
            pinjam_buku()
        elif pilihan == 6:
            kembalikan_buku()
        elif pilihan == 0:
            print("Terima kasih telah menggunakan PerpusMini!")
            break
        else:
            print("Pilihan tidak tersedia!")


if __name__ == "__main__":
    main()
