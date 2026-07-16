# Laporan Proyek Akhir

## Judul

Sistem Manajemen Event Organizer Berbasis Object-Oriented Programming Menggunakan Python.

## 1. Latar Belakang

Event organizer mengelola banyak data yang saling terkait. Data tersebut mencakup klien, vendor, paket acara, jadwal pelaksanaan, transaksi, dan pembayaran. Pencatatan manual berisiko menimbulkan duplikasi data, kesalahan perhitungan, dan keterlambatan pelaporan. Aplikasi berbasis Python dapat menstrukturkan proses tersebut melalui model objek yang sesuai dengan entitas nyata.

## 2. Rumusan Masalah

1. Bagaimana merancang sistem sederhana untuk mengelola klien, vendor, event, dan pemesanan?
2. Bagaimana menerapkan inheritance, encapsulation, polymorphism, dan composition pada studi kasus event organizer?
3. Bagaimana menyimpan data agar tetap tersedia setelah aplikasi ditutup?

## 3. Tujuan

1. Membangun aplikasi terminal untuk pengelolaan event organizer.
2. Menerapkan konsep utama OOP secara terukur.
3. Menyediakan perhitungan biaya, pembayaran, dan laporan ringkas.
4. Menyimpan data menggunakan format JSON.

## 4. Analisis Kebutuhan

### Kebutuhan Fungsional

- Sistem dapat mencatat klien.
- Sistem dapat mencatat vendor dan tarifnya.
- Sistem dapat mencatat paket event.
- Sistem dapat membuat pemesanan.
- Sistem dapat menghitung total biaya otomatis.
- Sistem dapat mencatat pembayaran bertahap.
- Sistem dapat mengubah status pemesanan.
- Sistem dapat menyimpan dan memuat data.

### Kebutuhan Nonfungsional

- Aplikasi menggunakan Python 3.10 atau lebih baru.
- Aplikasi berjalan melalui terminal VS Code.
- Data disimpan dalam JSON.
- Input penting divalidasi.

## 5. Perancangan Class

`Person` menjadi class abstrak. `Klien` dan `Vendor` menjadi class turunan. `Event` menyimpan paket acara. `Pemesanan` menghubungkan klien, event, vendor, dan pembayaran. `EventOrganizer` mengatur seluruh koleksi objek. `DataManager` menangani penyimpanan JSON.

## 6. Implementasi OOP

Inheritance diterapkan pada `Klien` dan `Vendor`. Encapsulation diterapkan melalui property, setter, atribut protected, dan atribut private. Polymorphism diterapkan pada method `get_role()` dan `tampilkan_info()`. Composition diterapkan pada class `Pemesanan` dan `EventOrganizer`.

## 7. Pengujian

Pengujian menggunakan modul `unittest`. Skenario pengujian mencakup inheritance dan polymorphism, composition, pembayaran bertahap, validasi status selesai, serta penyimpanan dan pemuatan data.

## 8. Kesimpulan

Aplikasi memenuhi kebutuhan dasar pengelolaan event organizer dan menerapkan konsep OOP yang disyaratkan. Struktur modular memisahkan model, service, utility, data, dan pengujian. JSON menyediakan penyimpanan sederhana tanpa ketergantungan library eksternal.
