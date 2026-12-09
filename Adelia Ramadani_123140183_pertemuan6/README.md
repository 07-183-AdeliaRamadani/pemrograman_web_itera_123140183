# Praktikum 6 — Pyramid dan PostgreSQL

**Nama:** Adelia Ramadani<br>
**NIM:** 123140183<br>
**Kelas:** PAW RB

REST API ini mengelola data mahasiswa dan mata kuliah menggunakan Pyramid, SQLAlchemy, PostgreSQL, dan migrasi Alembic. Setiap kelompok memiliki endpoint daftar, detail, tambah, ubah, dan hapus. `sks` dan `semester` harus berupa bilangan bulat positif; NIM dan kode mata kuliah unik.

## Persiapan Windows

Prasyarat: Python 3.10+, PostgreSQL yang berjalan, dan akses untuk membuat database. Buka Command Prompt dalam folder Pertemuan 6:

```cmd
cd /d "C:\Users\user\Downloads\Adelia_123140183_Pertemuan1\Adelia Ramadani_123140183_pertemuan6"
python -m venv venv
venv\Scripts\activate.bat
python -m pip install -e ".[testing]"
```

Di `psql -U postgres`, buat database dan pengguna **hanya jika belum ada**. Password berikut adalah contoh lokal praktikum, bukan untuk produksi:

```sql
CREATE USER pyramid_user WITH PASSWORD 'pyramid_pass';
CREATE DATABASE pyramid_mahasiswa OWNER pyramid_user;
```

Keluar dengan `\q`. Jika pengguna atau database sudah ada, gunakan yang tersedia dan sesuaikan URL di `development.ini` (bagian `[app:main]` dan `[alembic]`). Jangan menghapus atau membuat ulang database yang berisi data. Alternatif: atur variabel lingkungan `DATABASE_URL` agar dipakai oleh aplikasi, Alembic, dan seed. Jangan unggah password asli ke GitHub.

Kemudian migrasikan tabel, isi data contoh, dan jalankan server:

```cmd
alembic -c development.ini upgrade head
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
pserve development.ini --reload
```

Seed aman dijalankan berulang: tiga kode mata kuliah yang sudah ada akan dilewati, bukan ditimpa. Server mendengarkan di `http://127.0.0.1:6543`.

## Pengujian API

Biarkan server berjalan. Buka CMD kedua, masuk ke folder yang sama, aktifkan `venv`, lalu jalankan:

```cmd
python cek_api.py
```

Skrip mengirim HTTP ke server yang sedang berjalan dan mencetak respons untuk seluruh endpoint Mahasiswa dan Matakuliah: GET daftar, POST tidak lengkap (400), POST valid, GET detail, PUT, DELETE, dan GET setelah hapus (404). Data uji memiliki kode acak dan skrip menghapus hanya data uji yang dibuatnya.

| Metode | Endpoint | Fungsi |
| --- | --- | --- |
| GET | `/api/mahasiswa` dan `/api/matakuliah` | Lihat daftar |
| GET | `/api/mahasiswa/{id}` dan `/api/matakuliah/{id}` | Lihat detail |
| POST | `/api/mahasiswa` dan `/api/matakuliah` | Tambah JSON |
| PUT | `/api/mahasiswa/{id}` dan `/api/matakuliah/{id}` | Ubah sebagian field |
| DELETE | `/api/mahasiswa/{id}` dan `/api/matakuliah/{id}` | Hapus |

Contoh GET dengan CMD:

```cmd
curl.exe http://127.0.0.1:6543/api/matakuliah
```

Pengujian otomatis menggunakan database SQLite sementara yang terpisah, tidak mengubah PostgreSQL:

```cmd
python -m unittest discover -s tests -v
```

### Uji sementara jika PostgreSQL belum terpasang

Pilihan ini hanya untuk memeriksa fitur dan mengambil bukti awal, **bukan pengganti persyaratan PostgreSQL**. Setelah PostgreSQL terpasang, buka terminal CMD baru tanpa variabel `DATABASE_URL`, lalu jalankan migrasi dan seed pada PostgreSQL sesuai panduan di atas.

Di CMD pertama, setelah `venv` aktif dan berada di folder proyek:

```cmd
set DATABASE_URL=sqlite:///praktikum6.sqlite
alembic -c development.ini upgrade head
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
pserve development.ini
```

Biarkan terminal pertama tetap terbuka. Di CMD kedua:

```cmd
cd /d "C:\Users\user\Downloads\Adelia_123140183_Pertemuan1\Adelia Ramadani_123140183_pertemuan6"
venv\Scripts\activate.bat
python cek_api.py
```

File `praktikum6.sqlite` adalah data uji lokal yang diabaikan Git. `set` hanya berlaku pada jendela CMD tempat perintah dijalankan.

## Screenshot pengujian

Screenshot asli dari PowerShell menunjukkan pengujian HTTP kedua kelompok endpoint setelah migrasi dan pengisian data pada **PostgreSQL**. Seluruh operasi CRUD berhasil; respons 400 untuk data yang tidak lengkap dan 404 setelah data uji dihapus adalah hasil yang diharapkan.

![Hasil pengujian API Mahasiswa dan Matakuliah di terminal](screenshots/hasil-pengujian-api.png)

## Struktur

`pyramid_mahasiswa/models` berisi dua model ORM, `views` berisi handler dan validasi, `routes.py` mendaftarkan rute beserta predikat metode HTTP, `alembic/versions` menyimpan dua migrasi, dan `scripts/initialize_db.py` menyediakan tiga data contoh mata kuliah. `venv`, database lokal, serta cache Python diabaikan oleh `.gitignore`.
