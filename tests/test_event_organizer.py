"""Pengujian otomatis menggunakan unittest bawaan Python."""

import tempfile
import unittest
from pathlib import Path

from models.klien import Klien
from models.vendor import Vendor
from models.event import Event
from services.data_manager import DataManager
from services.event_organizer import EventOrganizer


class EventOrganizerTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        path = Path(self.temp_dir.name) / "data.json"
        self.app = EventOrganizer(DataManager(path))

        self.klien = Klien(
            "K001", "Andi Saputra", "081234567890", "andi@mail.com", "Jakarta"
        )
        self.vendor = Vendor(
            "V001",
            "Cahaya Dekorasi",
            "081234567891",
            "vendor@mail.com",
            "Dekorasi",
            2_000_000,
        )
        self.event = Event(
            "E001",
            "Paket Pernikahan Silver",
            "Pernikahan",
            10_000_000,
            100,
            "Paket pernikahan untuk 100 tamu.",
        )

        self.app.tambah_klien(self.klien)
        self.app.tambah_vendor(self.vendor)
        self.app.tambah_event(self.event)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_inheritance_dan_polymorphism(self) -> None:
        self.assertEqual(self.klien.get_role(), "Klien")
        self.assertEqual(self.vendor.get_role(), "Vendor")
        self.assertIn("[Klien]", self.klien.tampilkan_info())
        self.assertIn("[Vendor]", self.vendor.tampilkan_info())

    def test_membuat_pemesanan_dengan_composition(self) -> None:
        transaksi = self.app.buat_pemesanan(
            "P001", "K001", "E001", "2026-12-20", "Gedung Serbaguna", 100, ["V001"]
        )
        self.assertIs(transaksi.klien, self.klien)
        self.assertIs(transaksi.event, self.event)
        self.assertEqual(transaksi.hitung_total_biaya(), 12_000_000)

    def test_pembayaran_bertahap(self) -> None:
        transaksi = self.app.buat_pemesanan(
            "P001", "K001", "E001", "2026-12-20", "Gedung Serbaguna", 100, []
        )
        transaksi.bayar(5_000_000, "Transfer")
        self.assertEqual(transaksi.pembayaran.status, "Dibayar Sebagian")
        transaksi.bayar(5_000_000, "Transfer")
        self.assertEqual(transaksi.pembayaran.status, "Lunas")

    def test_status_selesai_harus_lunas(self) -> None:
        transaksi = self.app.buat_pemesanan(
            "P001", "K001", "E001", "2026-12-20", "Gedung Serbaguna", 100, []
        )
        with self.assertRaises(ValueError):
            transaksi.ubah_status("Selesai")

    def test_simpan_dan_muat_data(self) -> None:
        self.app.buat_pemesanan(
            "P001", "K001", "E001", "2026-12-20", "Gedung Serbaguna", 100, ["V001"]
        )
        self.app.simpan_data()

        app_baru = EventOrganizer(self.app.data_manager)
        app_baru.muat_data()
        self.assertEqual(len(app_baru.klien), 1)
        self.assertEqual(len(app_baru.vendor), 1)
        self.assertEqual(len(app_baru.event), 1)
        self.assertEqual(len(app_baru.pemesanan), 1)


if __name__ == "__main__":
    unittest.main()
