# Sistem Manajemen Event Organizer Berbasis OOP

Proyek ini merupakan implementasi tugas Bahasa Pemrograman menggunakan Python dan Object-Oriented Programming. Aplikasi berjalan melalui terminal dan menyimpan data ke dalam JSON.

## Fitur

- Pengelolaan klien.
- Pengelolaan vendor.
- Pengelolaan paket event.
- Pembuatan pemesanan.
- Penambahan vendor pada pemesanan.
- Perhitungan biaya otomatis.
- Pembayaran bertahap.
- Perubahan status pemesanan.
- Laporan ringkas pendapatan dan piutang.
- Penyimpanan permanen dengan JSON.

## Persyaratan

- Python 3.10 atau lebih baru.
- Tidak membutuhkan library eksternal.

## Menjalankan di VS Code

1. Ekstrak ZIP.
2. Buka folder proyek di VS Code.
3. Buka menu `Terminal > New Terminal`.
4. Jalankan:

```bash
python main.py
```

Pada sebagian komputer Windows, gunakan:

```bash
py main.py
```

## Menjalankan pengujian

Dari folder utama proyek:

```bash
python -m unittest tests.test_event_organizer -v
```

## Struktur utama

- `models/`: class domain.
- `services/`: pengelolaan data dan logika bisnis.
- `utils/`: validasi input CLI.
- `data/`: penyimpanan JSON.
- `tests/`: pengujian otomatis.
- `docs/`: dokumentasi tugas.
