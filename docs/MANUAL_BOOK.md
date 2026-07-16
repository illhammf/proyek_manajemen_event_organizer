# Manual Book

## Nama Aplikasi

Sistem Manajemen Event Organizer Berbasis Object-Oriented Programming.

## Tujuan

Aplikasi membantu pengelola event mencatat klien, vendor, paket acara, pemesanan, pembayaran, serta status pelaksanaan acara.

## Cara Menjalankan

1. Buka folder proyek di VS Code.
2. Buka terminal.
3. Jalankan `python main.py`.
4. Pilih menu dengan memasukkan nomor.

## Alur Penggunaan

1. Tambahkan data klien.
2. Tambahkan vendor yang tersedia.
3. Tambahkan paket event.
4. Buat pemesanan menggunakan ID klien, ID event, dan ID vendor.
5. Catat pembayaran melalui menu pembayaran.
6. Ubah status pemesanan sesuai perkembangan acara.
7. Buka laporan ringkas untuk melihat tagihan, pembayaran, dan piutang.
8. Gunakan menu simpan atau keluar agar data tersimpan ke JSON.

## Format Tanggal

Gunakan format `YYYY-MM-DD`, contoh `2026-12-20`.

## Status Pemesanan

- Menunggu
- Dikonfirmasi
- Berjalan
- Selesai
- Dibatalkan

Pemesanan hanya dapat berstatus `Selesai` jika pembayaran sudah lunas.
