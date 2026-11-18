# Praktikum 5 - Python Object-Oriented Programming

**Nama:** Adelia Ramadani<br>
**NIM:** 123140183<br>
**Kelas Praktikum:** PAW RB

## Deskripsi

Tugas ini membangun **Sistem Manajemen Perpustakaan** berbasis konsol menggunakan Python. Sistem dapat menambah item, menampilkan katalog, mencari berdasarkan ID atau judul, meminjam, serta mengembalikan item.

Data pada demo menggunakan koleksi contoh untuk membuktikan fitur program, bukan data transaksi perpustakaan nyata.

## Empat konsep OOP yang diterapkan

| Konsep | Penerapan |
| --- | --- |
| Class & object | `Library`, `Member`, `Book`, dan `Magazine` dibuat sebagai class yang diinstansiasi pada `main.py`. |
| Abstraction | `LibraryItem(ABC)` tidak dapat diinstansiasi langsung dan mewajibkan `get_detail()` serta `hitung_denda()`. |
| Inheritance | `Book` dan `Magazine` mewarisi `LibraryItem` dan memanggil `super().__init__()`. |
| Encapsulation | Status pinjam disimpan sebagai `__dipinjam`; koleksi `Library` sebagai `__koleksi`; daftar pinjaman `Member` sebagai `__pinjaman`. Semua diakses melalui method/property aman. |
| Polymorphism | `Book` dan `Magazine` mengimplementasikan `get_detail()` dan `hitung_denda()` berbeda, tetapi diproses seragam pada katalog maupun loop denda. |
| Property decorator | `LibraryItem.is_dipinjam`, `LibraryItem.status`, dan `Member.pinjaman` memberi akses baca yang terkendali. |

## Struktur folder

```text
Adelia Ramadani_123140183_pertemuan5/
├── latihan/
│   ├── 01_everything_is_object.py
│   ├── 01_procedural_vs_oop.py
│   ├── 02_class_object.py
│   ├── 03_inheritance.py
│   ├── 04_encapsulation.py
│   ├── 05_polymorphism.py
│   └── 06_abstract_class.py
├── tugas_perpustakaan/
│   ├── __init__.py
│   ├── library_item.py
│   ├── library.py
│   ├── member.py
│   └── main.py
├── .gitignore
├── README.md
└── test_library.py
```

## Cara menjalankan

Prasyarat: Python 3.10 atau lebih baru. Buka terminal VS Code di dalam folder `Adelia Ramadani_123140183_pertemuan5`, lalu jalankan:

```powershell
python -m tugas_perpustakaan.main
```

Jika Windows memakai Python Launcher, gunakan:

```powershell
py -m tugas_perpustakaan.main
```

Untuk menjalankan seluruh pengujian otomatis:

```powershell
python -m unittest -v test_library.py
```

## Bukti output terminal asli

Screenshot berikut diambil dari terminal asli setelah menjalankan `python -m tugas_perpustakaan.main`. Gambar memperlihatkan penambahan empat item, katalog, pencarian, peminjaman, status property, katalog item tersedia, perhitungan denda polymorphic, serta pengembalian.

![Output asli Sistem Manajemen Perpustakaan di terminal](screenshots/hasil-eksekusi-terminal-asli.png)

## Pengujian

`test_library.py` menggunakan `unittest` dari standard library. Skenario meliputi abstraksi, polymorphism, enkapsulasi status pinjaman, ID duplikat, pencarian, peminjaman, pengembalian, dan data transaksi yang tidak ditemukan.

Tidak ada paket pihak ketiga, database, maupun API yang diperlukan.
