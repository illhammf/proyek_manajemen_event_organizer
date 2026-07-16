"""Model Vendor sebagai class turunan dari Person."""

from models.person import Person


class Vendor(Person):
    def __init__(
        self,
        person_id: str,
        nama: str,
        telepon: str,
        email: str,
        jenis_layanan: str,
        tarif: float,
        tersedia: bool = True,
    ) -> None:
        super().__init__(person_id, nama, telepon, email)
        self.jenis_layanan = jenis_layanan
        self.tarif = tarif
        self._tersedia = bool(tersedia)

    @property
    def jenis_layanan(self) -> str:
        return self._jenis_layanan

    @jenis_layanan.setter
    def jenis_layanan(self, value: str) -> None:
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Jenis layanan minimal terdiri dari 3 karakter.")
        self._jenis_layanan = value

    @property
    def tarif(self) -> float:
        return self._tarif

    @tarif.setter
    def tarif(self, value: float) -> None:
        value = float(value)
        if value < 0:
            raise ValueError("Tarif vendor tidak boleh negatif.")
        self._tarif = value

    @property
    def tersedia(self) -> bool:
        return self._tersedia

    def set_ketersediaan(self, tersedia: bool) -> None:
        self._tersedia = bool(tersedia)

    def get_role(self) -> str:
        return "Vendor"

    def hitung_biaya(self, jumlah_unit: int = 1) -> float:
        if jumlah_unit <= 0:
            raise ValueError("Jumlah unit harus lebih dari 0.")
        return self.tarif * jumlah_unit

    def tampilkan_info(self) -> str:
        status = "Tersedia" if self.tersedia else "Tidak tersedia"
        return (
            f"[{self.get_role()}] {self.person_id} | {self.nama} | "
            f"{self.jenis_layanan} | Rp{self.tarif:,.0f} | {status}"
        )

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update(
            {
                "jenis_layanan": self.jenis_layanan,
                "tarif": self.tarif,
                "tersedia": self.tersedia,
            }
        )
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Vendor":
        return cls(
            data["person_id"],
            data["nama"],
            data["telepon"],
            data["email"],
            data["jenis_layanan"],
            data["tarif"],
            data.get("tersedia", True),
        )
