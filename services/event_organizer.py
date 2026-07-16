"""Service utama yang mengelola seluruh objek dalam aplikasi."""

from datetime import datetime
from models.klien import Klien
from models.vendor import Vendor
from models.event import Event
from models.pembayaran import Pembayaran
from models.pemesanan import Pemesanan
from services.data_manager import DataManager


class EventOrganizer:
    """Facade aplikasi sekaligus contoh composition tingkat sistem."""

    def __init__(self, data_manager: DataManager) -> None:
        self.data_manager = data_manager
        self.klien: dict[str, Klien] = {}
        self.vendor: dict[str, Vendor] = {}
        self.event: dict[str, Event] = {}
        self.pemesanan: dict[str, Pemesanan] = {}

    def tambah_klien(self, klien: Klien) -> None:
        if klien.person_id in self.klien:
            raise ValueError("ID klien sudah digunakan.")
        self.klien[klien.person_id] = klien

    def tambah_vendor(self, vendor: Vendor) -> None:
        if vendor.person_id in self.vendor:
            raise ValueError("ID vendor sudah digunakan.")
        self.vendor[vendor.person_id] = vendor

    def tambah_event(self, event: Event) -> None:
        if event.event_id in self.event:
            raise ValueError("ID event sudah digunakan.")
        self.event[event.event_id] = event

    def cari_klien(self, kata_kunci: str) -> list[Klien]:
        keyword = kata_kunci.lower().strip()
        return [
            item
            for item in self.klien.values()
            if keyword in item.person_id.lower() or keyword in item.nama.lower()
        ]

    def cari_vendor(self, kata_kunci: str) -> list[Vendor]:
        keyword = kata_kunci.lower().strip()
        return [
            item
            for item in self.vendor.values()
            if keyword in item.person_id.lower()
            or keyword in item.nama.lower()
            or keyword in item.jenis_layanan.lower()
        ]

    def cari_event(self, kata_kunci: str) -> list[Event]:
        keyword = kata_kunci.lower().strip()
        return [
            item
            for item in self.event.values()
            if keyword in item.event_id.lower()
            or keyword in item.nama_event.lower()
            or keyword in item.jenis_event.lower()
        ]

    def buat_pemesanan(
        self,
        pemesanan_id: str,
        klien_id: str,
        event_id: str,
        tanggal_acara: str,
        lokasi: str,
        jumlah_tamu: int,
        vendor_ids: list[str] | None = None,
    ) -> Pemesanan:
        pemesanan_id = pemesanan_id.upper()
        klien_id = klien_id.upper()
        event_id = event_id.upper()
        vendor_ids = [item.upper() for item in (vendor_ids or [])]

        if pemesanan_id in self.pemesanan:
            raise ValueError("ID pemesanan sudah digunakan.")
        if klien_id not in self.klien:
            raise ValueError("Klien tidak ditemukan.")
        if event_id not in self.event:
            raise ValueError("Event tidak ditemukan.")
        if self.event[event_id].status != Event.STATUS_AKTIF:
            raise ValueError("Event sedang tidak aktif.")

        vendors: list[Vendor] = []
        for vendor_id in vendor_ids:
            if vendor_id not in self.vendor:
                raise ValueError(f"Vendor {vendor_id} tidak ditemukan.")
            if not self.vendor[vendor_id].tersedia:
                raise ValueError(f"Vendor {vendor_id} tidak tersedia.")
            vendors.append(self.vendor[vendor_id])

        transaksi = Pemesanan(
            pemesanan_id,
            self.klien[klien_id],
            self.event[event_id],
            tanggal_acara,
            lokasi,
            jumlah_tamu,
            vendors,
        )
        self.pemesanan[pemesanan_id] = transaksi
        self.klien[klien_id].tambah_pemesanan(pemesanan_id)
        return transaksi

    def hapus_pemesanan(self, pemesanan_id: str) -> None:
        pemesanan_id = pemesanan_id.upper()
        transaksi = self.pemesanan.get(pemesanan_id)
        if transaksi is None:
            raise ValueError("Pemesanan tidak ditemukan.")
        if transaksi.pembayaran.total_dibayar > 0:
            raise ValueError("Pemesanan dengan pembayaran masuk tidak dapat dihapus.")
        transaksi.klien.hapus_pemesanan(pemesanan_id)
        del self.pemesanan[pemesanan_id]

    def proses_pembayaran(self, pemesanan_id: str, jumlah: float, metode: str) -> None:
        transaksi = self.get_pemesanan(pemesanan_id)
        transaksi.bayar(jumlah, metode)

    def ubah_status_pemesanan(self, pemesanan_id: str, status: str) -> None:
        transaksi = self.get_pemesanan(pemesanan_id)
        transaksi.ubah_status(status)

    def get_pemesanan(self, pemesanan_id: str) -> Pemesanan:
        transaksi = self.pemesanan.get(pemesanan_id.upper())
        if transaksi is None:
            raise ValueError("Pemesanan tidak ditemukan.")
        return transaksi

    def laporan_ringkas(self) -> dict:
        total_tagihan = sum(item.pembayaran.total_tagihan for item in self.pemesanan.values())
        total_dibayar = sum(item.pembayaran.total_dibayar for item in self.pemesanan.values())
        return {
            "jumlah_klien": len(self.klien),
            "jumlah_vendor": len(self.vendor),
            "jumlah_event": len(self.event),
            "jumlah_pemesanan": len(self.pemesanan),
            "total_tagihan": total_tagihan,
            "total_dibayar": total_dibayar,
            "piutang": total_tagihan - total_dibayar,
            "dibuat_pada": datetime.now().isoformat(timespec="seconds"),
        }

    def to_dict(self) -> dict:
        return {
            "klien": [item.to_dict() for item in self.klien.values()],
            "vendor": [item.to_dict() for item in self.vendor.values()],
            "event": [item.to_dict() for item in self.event.values()],
            "pemesanan": [item.to_dict() for item in self.pemesanan.values()],
        }

    def simpan_data(self) -> None:
        self.data_manager.save(self.to_dict())

    def muat_data(self) -> None:
        data = self.data_manager.load()

        self.klien = {
            item["person_id"]: Klien.from_dict(item) for item in data.get("klien", [])
        }
        self.vendor = {
            item["person_id"]: Vendor.from_dict(item) for item in data.get("vendor", [])
        }
        self.event = {
            item["event_id"]: Event.from_dict(item) for item in data.get("event", [])
        }
        self.pemesanan = {}

        for item in data.get("pemesanan", []):
            klien = self.klien.get(item["klien_id"])
            event = self.event.get(item["event_id"])
            vendors = [self.vendor[v_id] for v_id in item.get("vendor_ids", []) if v_id in self.vendor]
            if klien is None or event is None:
                continue

            pembayaran = Pembayaran.from_dict(item["pembayaran"])
            transaksi = Pemesanan(
                item["pemesanan_id"],
                klien,
                event,
                item["tanggal_acara"],
                item["lokasi"],
                item["jumlah_tamu"],
                vendors,
                item["status"],
                item.get("dibuat_pada"),
                pembayaran,
            )
            self.pemesanan[transaksi.pemesanan_id] = transaksi
