# Pemetaan Konsep OOP

## 1. Class dan Object

Class utama yang digunakan adalah `Person`, `Klien`, `Vendor`, `Event`, `Pembayaran`, `Pemesanan`, `DataManager`, dan `EventOrganizer`. Objek dibuat dan digunakan pada `main.py` serta pengujian otomatis.

## 2. Inheritance

`Klien` dan `Vendor` mewarisi class abstrak `Person`.

```python
class Klien(Person):
    ...

class Vendor(Person):
    ...
```

## 3. Encapsulation

Atribut menggunakan bentuk protected seperti `_nama` dan private seperti `__total_tagihan`. Akses dilakukan melalui property dan setter.

## 4. Polymorphism

Method `get_role()` dan `tampilkan_info()` memiliki implementasi berbeda pada `Klien` dan `Vendor`.

## 5. Composition

`Pemesanan` memiliki objek `Klien`, `Event`, beberapa objek `Vendor`, dan satu objek `Pembayaran`. `EventOrganizer` memiliki kumpulan seluruh objek tersebut.

## 6. Constructor

Setiap class menggunakan `__init__()` untuk menginisialisasi atribut objek.

## 7. Method

Proyek memiliki lebih dari 20 method yang relevan, termasuk tambah, cari, hitung biaya, bayar, ubah status, simpan, muat, dan laporan.
