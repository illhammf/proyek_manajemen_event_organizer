"""Program utama Sistem Manajemen Event Organizer.

Jalankan file ini melalui terminal VS Code:
    python main.py
"""

from pathlib import Path
from models.klien import Klien
from models.vendor import Vendor
from models.event import Event
from services.data_manager import DataManager
from services.event_organizer import EventOrganizer
from utils.input_helpers import input_float, input_int, input_tidak_kosong


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "event_organizer.json"


def cetak_garis() -> None:
    print("=" * 76)


def tampilkan_menu() -> None:
    cetak_garis()
    print("SISTEM MANAJEMEN EVENT ORGANIZER BERBASIS OOP")
    cetak_garis()
    print("1.  Tambah klien")
    print("2.  Lihat klien")
    print("3.  Tambah vendor")
    print("4.  Lihat vendor")
    print("5.  Tambah paket event")
    print("6.  Lihat paket event")
    print("7.  Buat pemesanan")
    print("8.  Lihat pemesanan")
    print("9.  Proses pembayaran")
    print("10. Ubah status pemesanan")
    print("11. Laporan ringkas")
    print("12. Simpan data")
    print("0.  Keluar")


def tambah_klien(app: EventOrganizer) -> None:
    klien = Klien(
        input_tidak_kosong("ID klien        : "),
        input_tidak_kosong("Nama             : "),
        input_tidak_kosong("Telepon          : "),
        input_tidak_kosong("Email            : "),
        input_tidak_kosong("Alamat           : "),
    )
    app.tambah_klien(klien)
    print("Klien berhasil ditambahkan.")


def tambah_vendor(app: EventOrganizer) -> None:
    vendor = Vendor(
        input_tidak_kosong("ID vendor        : "),
        input_tidak_kosong("Nama vendor      : "),
        input_tidak_kosong("Telepon          : "),
        input_tidak_kosong("Email            : "),
        input_tidak_kosong("Jenis layanan    : "),
        input_float("Tarif             : Rp", 0),
    )
    app.tambah_vendor(vendor)
    print("Vendor berhasil ditambahkan.")


def tambah_event(app: EventOrganizer) -> None:
    event = Event(
        input_tidak_kosong("ID event         : "),
        input_tidak_kosong("Nama paket       : "),
        input_tidak_kosong("Jenis event      : "),
        input_float("Harga dasar       : Rp", 0),
        input_int("Kapasitas tamu    : ", 1),
        input_tidak_kosong("Deskripsi        : "),
    )
    app.tambah_event(event)
    print("Paket event berhasil ditambahkan.")


def buat_pemesanan(app: EventOrganizer) -> None:
    vendor_input = input("ID vendor, pisahkan koma (opsional): ").strip()
    vendor_ids = [item.strip() for item in vendor_input.split(",") if item.strip()]
    transaksi = app.buat_pemesanan(
        input_tidak_kosong("ID pemesanan     : "),
        input_tidak_kosong("ID klien         : "),
        input_tidak_kosong("ID event         : "),
        input_tidak_kosong("Tanggal YYYY-MM-DD: "),
        input_tidak_kosong("Lokasi           : "),
        input_int("Jumlah tamu       : ", 1),
        vendor_ids,
    )
    print("Pemesanan berhasil dibuat.")
    print(transaksi.tampilkan_ringkasan())
    print(transaksi.pembayaran.tampilkan_ringkasan())


def tampilkan_daftar(items, kosong: str) -> None:
    if not items:
        print(kosong)
        return
    for nomor, item in enumerate(items, start=1):
        print(f"{nomor}. {item.tampilkan_info()}")


def main() -> None:
    app = EventOrganizer(DataManager(DATA_FILE))
    app.muat_data()

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        print()

        try:
            if pilihan == "1":
                tambah_klien(app)
            elif pilihan == "2":
                tampilkan_daftar(app.klien.values(), "Belum ada data klien.")
            elif pilihan == "3":
                tambah_vendor(app)
            elif pilihan == "4":
                tampilkan_daftar(app.vendor.values(), "Belum ada data vendor.")
            elif pilihan == "5":
                tambah_event(app)
            elif pilihan == "6":
                tampilkan_daftar(app.event.values(), "Belum ada paket event.")
            elif pilihan == "7":
                buat_pemesanan(app)
            elif pilihan == "8":
                if not app.pemesanan:
                    print("Belum ada pemesanan.")
                for item in app.pemesanan.values():
                    print(item.tampilkan_ringkasan())
                    print("   " + item.pembayaran.tampilkan_ringkasan())
            elif pilihan == "9":
                app.proses_pembayaran(
                    input_tidak_kosong("ID pemesanan     : "),
                    input_float("Jumlah pembayaran: Rp", 0.01),
                    input_tidak_kosong("Metode pembayaran: "),
                )
                print("Pembayaran berhasil dicatat.")
            elif pilihan == "10":
                print("Status: Menunggu, Dikonfirmasi, Berjalan, Selesai, Dibatalkan")
                app.ubah_status_pemesanan(
                    input_tidak_kosong("ID pemesanan     : "),
                    input_tidak_kosong("Status baru      : "),
                )
                print("Status pemesanan berhasil diperbarui.")
            elif pilihan == "11":
                laporan = app.laporan_ringkas()
                for kunci, nilai in laporan.items():
                    if kunci in {"total_tagihan", "total_dibayar", "piutang"}:
                        print(f"{kunci.replace('_', ' ').title():20}: Rp{nilai:,.0f}")
                    else:
                        print(f"{kunci.replace('_', ' ').title():20}: {nilai}")
            elif pilihan == "12":
                app.simpan_data()
                print("Data berhasil disimpan.")
            elif pilihan == "0":
                app.simpan_data()
                print("Data disimpan. Program selesai.")
                break
            else:
                print("Pilihan menu tidak tersedia.")
        except (ValueError, KeyError) as error:
            print(f"Gagal: {error}")

        input("\nTekan Enter untuk melanjutkan...")


if __name__ == "__main__":
    main()
