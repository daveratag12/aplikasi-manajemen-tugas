# Aplikasi Manajemen Tugas

Aplikasi desktop sederhana untuk membantu pengguna mengelola tugas perkuliahan menggunakan Python, Tkinter, dan MySQL.

## Fitur Aplikasi
- Login dan Register pengguna
- Menambahkan tugas (Create)
- Melihat daftar tugas (Read)
- Mengubah data tugas (Update)
- Menghapus tugas (Delete)
- Mengelola mata kuliah
- Dashboard untuk melihat ringkasan tugas

## Teknologi yang Digunakan
- Python
- Tkinter
- MySQL
- GitHub

## Struktur Folder
```text
aplikasi-manajemen-tugas/
├── config/
├── database/
├── ui/
├── main.py
├── requirements.txt
└── README.md
```

## Cara Menjalankan Aplikasi

1. Install Python di komputer.
2. Install MySQL.
3. Buat database dengan mengimpor file `database/student_task_management.sql`.
4. Sesuaikan konfigurasi koneksi database pada `config/database.py`.
5. Install library yang dibutuhkan:

```bash
pip install -r requirements.txt
```

6. Jalankan aplikasi:

```bash
python main.py
```

## Repository GitHub

Source code aplikasi dapat dilihat melalui tautan berikut:

https://github.com/daveratq12/aplikasi-manajemen-tugas

## Keterangan

Aplikasi ini dibuat sebagai tugas pembelajaran mata kuliah Rekayasa Perangkat Lunak.
