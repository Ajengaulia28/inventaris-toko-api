# inventaris-toko-api.
# API Manajemen Inventaris Toko

## Identitas Mahasiswa
- Nama  : Ajeng Aulia Indriyani
- NPM   : 2371020020
- Kelas : 7A
- Kelompok : 1 (Satu)

## Tautan
- Repositori GitHub : https://github.com/Ajengaulia28/inventaris-toko-api.git
- Video Tutorial    : https://drive.google.com/drive/folders/1w6tJBY5rOC-HnZT49OOQOF3LiaCDm4vY?usp=sharing

## Deskripsi
REST API sederhana untuk mengelola data produk toko (tambah, lihat, ubah, hapus)
menggunakan Python dan Flask, dengan penerapan OOP (Encapsulation, Inheritance,
Polymorphism) dan dikemas dalam Docker.

## Endpoint
| Method | Endpoint | Fungsi |
|---|---|---|
| GET | /produk | Daftar produk |
| GET | /produk/<id> | Detail produk |
| POST| /produk | Tambah produk |
| PUT | /produk/<id> | Ubah produk |
| GET | /laporan | Ringkasan inventaris |
| DELETE | /produk/<id> | Hapus produk |

## Cara Menjalankan
    docker build -t inventaris-api .
    docker run -p 5000:5000 inventaris-api

Akses di http://localhost:5000/produk