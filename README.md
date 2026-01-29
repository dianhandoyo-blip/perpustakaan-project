# Sistem Perpustakaan Sederhana (Client–Server)

## Deskripsi
Project ini merupakan aplikasi perpustakaan sederhana berbasis Python yang menerapkan konsep
Object Oriented Programming (OOP), percabangan, perulangan, function, list, dan string.

Aplikasi menggunakan arsitektur Client dan Server dengan REST API, di mana Server bertugas
menyimpan dan mengelola data buku, sedangkan Client digunakan untuk mengakses layanan Server
melalui permintaan HTTP.

Project ini dibuat untuk memenuhi tugas pemrograman Client–Server.

## Fitur Aplikasi
- Menambahkan data buku
- Melihat daftar buku
- Meminjam buku
- Mengembalikan buku

## Teknologi yang Digunakan
- Python
- FastAPI (Server)
- Requests (Client)
- CMD dan Notepad

## Struktur Folder
perpustakaan-project/
│
├── server.py
├── client.py
├── perpustakaan.py
├── README.md

## Penjelasan File
- `perpustakaan.py`  
  Program perpustakaan sederhana berbasis console yang menerapkan OOP, percabangan,
  perulangan, list, dan function. Digunakan untuk memenuhi soal nomor 1.

- `server.py`  
  Program Server menggunakan FastAPI yang menyediakan REST API untuk mengelola data buku.

- `client.py`  
  Program Client yang digunakan untuk mengakses Server menggunakan HTTP request.

## Cara Menjalankan Server
1. Buka Command Prompt (CMD)
2. Masuk ke folder project:
cd perpustakaan-project
3. Jalankan server dengan perintah:

uvicorn server:app --reload
4. Server akan berjalan di alamat:

http://127.0.0.1:8000

## Cara Menjalankan Client
1. Buka CMD baru (jangan tutup CMD server)
2. Masuk ke folder project
3. Jalankan client dengan perintah:

python client.py
4. Client akan menampilkan menu:
- Tambah buku
- Lihat daftar buku
- Pinjam buku
- Kembalikan buku

## Pengujian API
Pengujian aplikasi dilakukan dengan dua cara:
1. Menggunakan program `client.py`
2. Mengakses FastAPI Swagger UI melalui browser:

http://127.0.0.1:8000/docs

## Penjelasan Client–Server
- Server bertugas menyimpan dan mengelola data buku menggunakan list dan konsep OOP.
- Client mengirimkan request ke Server menggunakan metode HTTP (GET, POST, PUT).
- Server memproses request dan mengirimkan response ke Client.

## Catatan
- Pastikan Server sudah dijalankan sebelum menjalankan Client.
- Data buku disimpan sementara selama Server aktif (tidak menggunakan database).
- Aplikasi dijalankan secara lokal.

## Author
Nama: Dian Fadila Afla Widyadana Handoyo	24.83.1129
			Makaria Delima Madeline Noy		      24.83.1152
Project: Sistem Perpustakaan Sederhana

