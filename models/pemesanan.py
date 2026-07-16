"""Model Pemesanan.

Pemesanan menerapkan composition karena menyimpan objek Klien, Event,
Vendor, dan Pembayaran di dalam satu objek transaksi.
"""

from datetime import date, datetime
from models.klien import Klien
from models.vendor import Vendor
from models.event import Event
from models.pembayaran import Pembayaran


class Pemesanan:
    STATUS = {"Menunggu", "Dikonfirmasi", "Berjalan", "Selesai", "Dibatalkan"}

    def __init__(
        self,
        pemesanan_id: str,
        klien: Klien,
        event: Event,
        tanggal_acara: str,
        lokasi: str,
        jumlah_tamu: int,
        vendors: list[Vendor] | None = None,
        status: str = "Menunggu",
        dibuat_pada: str | None = None,
        pembayaran: Pembayaran | None = None,
    ) -> None:
        self.pemesanan_id = pemesanan_id
        self.klien = klien
        self.event = event
        self.tanggal_acara = tanggal_acara
        self.lokasi = lokasi
        self.jumlah_tamu = jumlah_tamu
        self.vendors = vendors or []
        self.status = status
        self.dibuat_pada = dibuat_pada or datetime.now().isoformat(timespec="seconds")

        total = self.hitung_total_biaya()
        self.pembayaran = pembayaran or Pembayaran(total)

    @property
    def pemesanan_id(self) -> str:
        return self._pemesanan_id

    @pemesanan_id.setter
    def pemesanan_id(self, value: str) -> None:
        value = value.strip().upper()
        if not value:
            raise ValueError("ID pemesanan tidak boleh kosong.")
        self._pemesanan_id = value

    @property
    def tanggal_acara(self) -> str:
        return self._tanggal_acara

    @tanggal_acara.setter
    def tanggal_acara(self, value: str) -> None:
        try:
            parsed = date.fromisoformat(value)
        except ValueError as exc:
            raise ValueError("Tanggal harus menggunakan format YYYY-MM-DD.") from exc
        self._tanggal_acara = parsed.isoformat()

    @property
    def lokasi(self) -> str:
        return self._lokasi

    @lokasi.setter
    def lokasi(self, value: str) -> None:
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Lokasi minimal terdiri dari 3 karakter.")
        self._lokasi = value

    @property
    def jumlah_tamu(self) -> int:
        return self._jumlah_tamu

    @jumlah_tamu.setter
    def jumlah_tamu(self, value: int) -> None:
        value = int(value)
        if value <= 0:
            raise ValueError("Jumlah tamu harus lebih dari 0.")
        self._jumlah_tamu = value

    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, value: str) -> None:
        if value not in self.STATUS:
            raise ValueError("Status pemesanan tidak valid.")
        self._status = value

    def tambah_vendor(self, vendor: Vendor) -> None:
        if any(item.person_id == vendor.person_id for item in self.vendors):
            raise ValueError("Vendor sudah ditambahkan ke pemesanan.")
        if not vendor.tersedia:
            raise ValueError("Vendor sedang tidak tersedia.")
        self.vendors.append(vendor)
        self._sinkronkan_tagihan()

    def hapus_vendor(self, vendor_id: str) -> None:
        jumlah_awal = len(self.vendors)
        self.vendors = [v for v in self.vendors if v.person_id != vendor_id.upper()]
        if len(self.vendors) == jumlah_awal:
            raise ValueError("Vendor tidak ditemukan pada pemesanan.")
        self._sinkronkan_tagihan()

    def hitung_total_biaya(self) -> float:
        biaya_event = self.event.hitung_harga(self.jumlah_tamu)
        biaya_vendor = sum(vendor.hitung_biaya() for vendor in self.vendors)
        return biaya_event + biaya_vendor

    def _sinkronkan_tagihan(self) -> None:
        """Memperbarui tagihan setelah komposisi vendor berubah."""
        total_baru = self.hitung_total_biaya()
        sudah_dibayar = self.pembayaran.total_dibayar if hasattr(self, "pembayaran") else 0
        if sudah_dibayar > total_baru:
            raise ValueError("Total baru lebih kecil daripada pembayaran yang sudah masuk.")

        riwayat = self.pembayaran._riwayat if hasattr(self, "pembayaran") else []
        pembayaran_baru = Pembayaran(total_baru)
        pembayaran_baru._Pembayaran__total_dibayar = sudah_dibayar
        pembayaran_baru._riwayat = list(riwayat)
        self.pembayaran = pembayaran_baru

    def ubah_status(self, status_baru: str) -> None:
        if status_baru == "Selesai" and self.pembayaran.status != "Lunas":
            raise ValueError("Pemesanan hanya dapat diselesaikan setelah pembayaran lunas.")
        self.status = status_baru

    def bayar(self, jumlah: float, metode: str) -> None:
        self.pembayaran.bayar(jumlah, metode)

    def tampilkan_ringkasan(self) -> str:
        return (
            f"{self.pemesanan_id} | {self.klien.nama} | {self.event.nama_event} | "
            f"{self.tanggal_acara} | {self.lokasi} | {self.status} | "
            f"{self.pembayaran.status}"
        )

    def to_dict(self) -> dict:
        return {
            "pemesanan_id": self.pemesanan_id,
            "klien_id": self.klien.person_id,
            "event_id": self.event.event_id,
            "tanggal_acara": self.tanggal_acara,
            "lokasi": self.lokasi,
            "jumlah_tamu": self.jumlah_tamu,
            "vendor_ids": [vendor.person_id for vendor in self.vendors],
            "status": self.status,
            "dibuat_pada": self.dibuat_pada,
            "pembayaran": self.pembayaran.to_dict(),
        }
