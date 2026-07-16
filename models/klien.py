"""Model Klien sebagai class turunan dari Person."""

from models.person import Person


class Klien(Person):
    def __init__(
        self,
        person_id: str,
        nama: str,
        telepon: str,
        email: str,
        alamat: str,
    ) -> None:
        super().__init__(person_id, nama, telepon, email)
        self.alamat = alamat
        self._pemesanan_ids: list[str] = []

    @property
    def alamat(self) -> str:
        return self._alamat

    @alamat.setter
    def alamat(self, value: str) -> None:
        value = value.strip()
        if len(value) < 5:
            raise ValueError("Alamat minimal terdiri dari 5 karakter.")
        self._alamat = value

    def get_role(self) -> str:
        return "Klien"

    def tambah_pemesanan(self, pemesanan_id: str) -> None:
        if pemesanan_id not in self._pemesanan_ids:
            self._pemesanan_ids.append(pemesanan_id)

    def hapus_pemesanan(self, pemesanan_id: str) -> None:
        if pemesanan_id in self._pemesanan_ids:
            self._pemesanan_ids.remove(pemesanan_id)

    def jumlah_pemesanan(self) -> int:
        return len(self._pemesanan_ids)

    def tampilkan_info(self) -> str:
        return (
            f"[{self.get_role()}] {self.person_id} | {self.nama} | "
            f"{self.telepon} | {self.email} | {self.alamat}"
        )

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({"alamat": self.alamat, "pemesanan_ids": self._pemesanan_ids})
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Klien":
        obj = cls(
            data["person_id"],
            data["nama"],
            data["telepon"],
            data["email"],
            data["alamat"],
        )
        obj._pemesanan_ids = list(data.get("pemesanan_ids", []))
        return obj
