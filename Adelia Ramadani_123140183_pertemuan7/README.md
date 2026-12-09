# Praktikum 7 — SQLAlchemy, Alembic, PostgreSQL, dan Pyramid

**Nama:** Adelia Ramadani<br>
**NIM:** 123140183<br>
**Kelas:** PAW RB

## Aplikasi

Katalog Kuliah adalah REST API untuk mengelola **mata kuliah** (`Course`) dan **tugas kuliah** (`Assignment`). Satu mata kuliah dapat memiliki banyak tugas melalui `assignments.course_id` yang menjadi foreign key ke `courses.id`. Kedua entitas mendukung tambah, lihat daftar, lihat detail, ubah, dan hapus secara *soft delete*. Mata kuliah dengan tugas aktif tidak dapat dihapus sampai tugas tersebut dihapus lebih dahulu (respons 409).

Arsitektur memisahkan model SQLAlchemy, schema Marshmallow, service layer, views Pyramid, serta migrasi Alembic. Input yang tidak valid menerima respons JSON 400. Kode mata kuliah unik, semester minimal 1, dan tugas hanya boleh merujuk mata kuliah yang aktif. Header CORS dan respons OPTIONS disediakan untuk klien browser. Frontend React pada modul adalah bonus dan tidak diperlukan untuk tugas backend ini.

## Persiapan Windows (PowerShell)

Proyek memakai Python 3.10–3.13 dan PostgreSQL lokal. Masuk ke folder ini:

```powershell
cd "C:\Users\user\Downloads\Adelia_123140183_Pertemuan1\Adelia Ramadani_123140183_pertemuan7"
py -3.13 -m venv venv
.\venv\Scripts\python.exe -m pip install -e '.[testing]'
Copy-Item .env.example .env
```

Edit `.env` dengan username, password, dan nama database PostgreSQL lokal. File `.env` diabaikan Git agar password tidak terunggah. Contoh `.env.example` tidak memuat password asli.

Proyek menggunakan database **`paw_pertemuan7`** terpisah dari Praktikum 6. Di `psql` sebagai pengguna `postgres`, jalankan perintah berikut **sekali saja jika database belum ada**:

```sql
CREATE DATABASE paw_pertemuan7 OWNER pyramid_user;
```

`pyramid_user` adalah role dari Praktikum 6. Jika menggunakan role lain, sesuaikan `DB_USER` dan `DB_PASSWORD` di `.env`, lalu jadikan role tersebut pemilik database. Jangan menghapus atau membuat ulang database yang telah berisi data.

Migrasi, isi data contoh, dan jalankan server:

```powershell
.\venv\Scripts\alembic.exe -c development.ini upgrade head
.\venv\Scripts\alembic.exe -c development.ini current
.\venv\Scripts\python.exe -m products_api.scripts.initialize_db
.\venv\Scripts\pserve.exe development.ini
```

Revisi Alembic terakhir adalah `001_courses_assignments (head)`. Seed menambahkan dua mata kuliah dan dua tugas contoh; aman dijalankan ulang tanpa menggandakan data. Server berjalan di `http://127.0.0.1:6544`, sehingga tidak berbenturan dengan Praktikum 6 di port 6543.

## Endpoint

| Metode | URL | Fungsi |
| --- | --- | --- |
| GET / POST | `/api/v1/courses` | Daftar / tambah mata kuliah |
| GET / PUT / DELETE | `/api/v1/courses/{id}` | Detail / ubah / hapus mata kuliah |
| GET / POST | `/api/v1/assignments` | Daftar / tambah tugas |
| GET / PUT / DELETE | `/api/v1/assignments/{id}` | Detail / ubah / hapus tugas |

Contoh JSON tambah mata kuliah:

```json
{"code":"IF3001","name":"Pengembangan Aplikasi Web","semester":5}
```

Contoh JSON tambah tugas (ganti `course_id` dengan ID hasil POST mata kuliah):

```json
{"course_id":1,"title":"Laporan praktikum","due_date":"2026-12-20","is_done":false}
```

## Pengujian

Saat server berjalan, buka PowerShell kedua, masuk ke folder proyek, lalu jalankan uji HTTP sungguhan terhadap PostgreSQL:

```powershell
.\venv\Scripts\python.exe cek_api.py
```

Skrip menguji respons 200, 201, 204, 400, 404, dan 409 pada kedua entitas. Data uji menggunakan kode acak dan di-*soft delete* setelah selesai. Data contoh tetap ada. Pengujian otomatis menggunakan SQLite di memori yang terpisah dari PostgreSQL:

```powershell
.\venv\Scripts\python.exe -m pytest -q
```

Hasil verifikasi: `4 passed`; migrasi PostgreSQL berada di `001_courses_assignments (head)` dan `alembic check` tidak menemukan perubahan skema yang tertinggal. Screenshot asli PowerShell berikut memperlihatkan pengujian HTTP pada PostgreSQL untuk kedua entitas, termasuk respons validasi 400, konflik relasi 409, dan 404 setelah *soft delete*.

![Hasil pengujian API Pertemuan 7 di PowerShell](screenshots/hasil-pengujian-postgresql.png)

## Struktur kode

- `products_api/models/`: model `Course` dan `Assignment`, relasi ORM, dan session factory.
- `products_api/schemas/`: validasi input serta serialisasi output dengan Marshmallow.
- `products_api/services/`: aturan bisnis, query, dan *soft delete*.
- `products_api/views/`: handler HTTP dan CORS.
- `products_api/alembic/versions/`: migrasi skema dua tabel dan foreign key.
- `products_api/scripts/initialize_db.py`: data contoh idempoten.
- `tests/test_api.py`: pengujian endpoint dan relasi dengan pytest.

`venv/`, `.env`, cache Python, dan `node_modules/` diabaikan oleh `.gitignore`.
