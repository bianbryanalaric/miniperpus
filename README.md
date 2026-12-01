# PerpusMini – Aplikasi Perpustakaan Mini

## Deskripsi
PerpusMini adalah aplikasi perpustakaan sederhana yang dibuat menggunakan bahasa pemrograman Python. Aplikasi ini digunakan untuk mengelola data buku serta mencatat proses peminjaman dan pengembalian buku.

Program dijalankan melalui terminal atau Visual Studio Code.

## Fitur Program
Berikut beberapa fitur yang tersedia di PerpusMini:

1. **Tambah Buku** – Menambahkan buku baru dengan memasukkan judul dan nama penulis.
2. **Tampilkan Buku** – Melihat seluruh data buku yang sudah dimasukkan.
3. **Ubah Data Buku** – Mengubah judul atau nama penulis.
4. **Hapus Buku** – Menghapus data buku yang tidak sedang dipinjam.
5. **Pinjam Buku** – Mengubah status buku dari Tersedia menjadi Dipinjam.
6. **Kembalikan Buku** – Mengubah status buku dari Dipinjam menjadi Tersedia.

## Ketentuan Program
- Jumlah buku maksimal 10.
- Setiap buku memiliki ID masing-masing.
- Buku yang baru ditambahkan memiliki status Tersedia.
- Buku yang sedang Dipinjam tidak bisa dipinjam kembali.
- Buku yang sedang Dipinjam tidak dapat dihapus.
- Status buku tidak berubah ketika data judul atau penulis diedit.

## Bahasa Pemrograman
- Python

## Cara Menjalankan Program
1. Buka folder proyek PerpusMini di Visual Studio Code.
2. Buka file `src/perpusmini.py`.
3. Buka terminal di Visual Studio Code.
4. Jalankan perintah berikut:

```bash
python src/perpusmini.py
```

5. Setelah program berjalan, pilih menu sesuai kebutuhan.

## Menu Program

| Pilihan | Keterangan |
|---|---|
| 1 | Tambah Buku |
| 2 | Tampilkan Buku |
| 3 | Ubah Data Buku |
| 4 | Hapus Buku |
| 5 | Pinjam Buku |
| 6 | Kembalikan Buku |
| 0 | Keluar |

## Struktur Folder

```text
PerpusMini/
├── src/
│   └── perpusmini.py
├── dokumen/
│   ├── algoritma.md
│   ├── pseudocode.md
│   ├── flowchart/
│   └── use-case/
├── ui/
│   └── Desain tampilan aplikasi
├── bukti-pengujian/
└── README.md
```

## Catatan
Data buku hanya disimpan selama program berjalan. Jika program ditutup, data yang sudah dimasukkan akan hilang karena aplikasi ini belum menggunakan database atau penyimpanan permanen.

## Penutup
Program PerpusMini dibuat sebagai proyek pembelajaran untuk menerapkan dasar-dasar pemrograman Python, seperti variabel, tipe data, percabangan, perulangan, list, dan fungsi.
