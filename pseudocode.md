# Pseudocode PerpusMini
```text
MULAI
  kapasitas = 10; daftar_buku = kosong; id_berikutnya = 1
  ULANGI
    TAMPILKAN menu 1-6 dan 0
    INPUT pilihan
    JIKA 1: periksa kapasitas; input judul/penulis; simpan status Tersedia
    JIKA 2: tampilkan seluruh data buku
    JIKA 3: cari ID; ubah judul/penulis; pertahankan status
    JIKA 4: cari ID; hapus hanya jika status Tersedia
    JIKA 5: cari ID; ubah Tersedia menjadi Dipinjam
    JIKA 6: cari ID; ubah Dipinjam menjadi Tersedia
    JIKA ID tidak ditemukan: tampilkan pesan kesalahan
    JIKA 0: keluar dari perulangan
  SAMPAI pilihan = 0
SELESAI
```
