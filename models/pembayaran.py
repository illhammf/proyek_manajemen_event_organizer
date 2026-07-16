"""Model Pembayaran yang dikomposisikan ke dalam Pemesanan."""

from datetime import datetime


class Pembayaran:
    def __init__(self, total_tagihan: float) -> None:
        total_tagihan = float(total_tagihan)
        if total_tagihan < 0:
            raise ValueError("Total tagihan tidak boleh negatif.")
        self.__total_tagihan = total_tagihan
        self.__total_dibayar = 0.0
        self._riwayat: list[dict] = []

    @property
    def total_tagihan(self) -> float:
        return self.__total_tagihan

    @property
    def total_dibayar(self) -> float:
        return self.__total_dibayar

    @property
    def sisa_tagihan(self) -> float:
        return max(0.0, self.total_tagihan - self.total_dibayar)

    @property
    def status(self) -> str:
        if self.total_dibayar <= 0:
            return "Belum Dibayar"
        if self.total_dibayar < self.total_tagihan:
            return "Dibayar Sebagian"
        return "Lunas"

    def bayar(self, jumlah: float, metode: str) -> None:
        jumlah = float(jumlah)
        metode = metode.strip()
        if jumlah <= 0:
            raise ValueError("Jumlah pembayaran harus lebih dari 0.")
        if jumlah > self.sisa_tagihan:
            raise ValueError("Jumlah pembayaran melebihi sisa tagihan.")
        if not metode:
            raise ValueError("Metode pembayaran tidak boleh kosong.")

        self.__total_dibayar += jumlah
        self._riwayat.append(
            {
                "tanggal": datetime.now().isoformat(timespec="seconds"),
                "jumlah": jumlah,
                "metode": metode,
            }
        )

    def tampilkan_ringkasan(self) -> str:
        return (
            f"Tagihan Rp{self.total_tagihan:,.0f} | "
            f"Dibayar Rp{self.total_dibayar:,.0f} | "
            f"Sisa Rp{self.sisa_tagihan:,.0f} | {self.status}"
        )

    def to_dict(self) -> dict:
        return {
            "total_tagihan": self.total_tagihan,
            "total_dibayar": self.total_dibayar,
            "riwayat": self._riwayat,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Pembayaran":
        obj = cls(data["total_tagihan"])
        obj.__total_dibayar = float(data.get("total_dibayar", 0))
        obj._riwayat = list(data.get("riwayat", []))
        return obj
