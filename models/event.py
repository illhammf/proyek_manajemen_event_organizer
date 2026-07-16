"""Model paket Event yang ditawarkan oleh Event Organizer."""


class Event:
    STATUS_AKTIF = "Aktif"
    STATUS_NONAKTIF = "Nonaktif"

    def __init__(
        self,
        event_id: str,
        nama_event: str,
        jenis_event: str,
        harga_dasar: float,
        kapasitas: int,
        deskripsi: str,
        status: str = STATUS_AKTIF,
    ) -> None:
        self.event_id = event_id
        self.nama_event = nama_event
        self.jenis_event = jenis_event
        self.harga_dasar = harga_dasar
        self.kapasitas = kapasitas
        self.deskripsi = deskripsi
        self.status = status

    @property
    def event_id(self) -> str:
        return self._event_id

    @event_id.setter
    def event_id(self, value: str) -> None:
        value = value.strip().upper()
        if not value:
            raise ValueError("ID event tidak boleh kosong.")
        self._event_id = value

    @property
    def nama_event(self) -> str:
        return self._nama_event

    @nama_event.setter
    def nama_event(self, value: str) -> None:
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Nama event minimal terdiri dari 3 karakter.")
        self._nama_event = value

    @property
    def jenis_event(self) -> str:
        return self._jenis_event

    @jenis_event.setter
    def jenis_event(self, value: str) -> None:
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Jenis event minimal terdiri dari 3 karakter.")
        self._jenis_event = value

    @property
    def harga_dasar(self) -> float:
        return self._harga_dasar

    @harga_dasar.setter
    def harga_dasar(self, value: float) -> None:
        value = float(value)
        if value < 0:
            raise ValueError("Harga dasar tidak boleh negatif.")
        self._harga_dasar = value

    @property
    def kapasitas(self) -> int:
        return self._kapasitas

    @kapasitas.setter
    def kapasitas(self, value: int) -> None:
        value = int(value)
        if value <= 0:
            raise ValueError("Kapasitas harus lebih dari 0.")
        self._kapasitas = value

    @property
    def deskripsi(self) -> str:
        return self._deskripsi

    @deskripsi.setter
    def deskripsi(self, value: str) -> None:
        value = value.strip()
        if not value:
            raise ValueError("Deskripsi tidak boleh kosong.")
        self._deskripsi = value

    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, value: str) -> None:
        if value not in {self.STATUS_AKTIF, self.STATUS_NONAKTIF}:
            raise ValueError("Status event tidak valid.")
        self._status = value

    def aktifkan(self) -> None:
        self.status = self.STATUS_AKTIF

    def nonaktifkan(self) -> None:
        self.status = self.STATUS_NONAKTIF

    def hitung_harga(self, jumlah_tamu: int) -> float:
        """Menambahkan biaya 2% per tamu yang melebihi kapasitas paket."""
        if jumlah_tamu <= 0:
            raise ValueError("Jumlah tamu harus lebih dari 0.")
        kelebihan = max(0, jumlah_tamu - self.kapasitas)
        biaya_tambahan = kelebihan * (self.harga_dasar * 0.02)
        return self.harga_dasar + biaya_tambahan

    def tampilkan_info(self) -> str:
        return (
            f"{self.event_id} | {self.nama_event} | {self.jenis_event} | "
            f"Rp{self.harga_dasar:,.0f} | Kapasitas {self.kapasitas} | {self.status}"
        )

    def to_dict(self) -> dict:
        return {
            "event_id": self.event_id,
            "nama_event": self.nama_event,
            "jenis_event": self.jenis_event,
            "harga_dasar": self.harga_dasar,
            "kapasitas": self.kapasitas,
            "deskripsi": self.deskripsi,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Event":
        return cls(**data)
