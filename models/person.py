"""Kelas dasar untuk seluruh orang yang terlibat dalam sistem.

File ini menunjukkan konsep:
1. Abstraction melalui ABC.
2. Encapsulation melalui atribut protected dan property.
3. Polymorphism melalui method abstract yang di-override class turunan.
"""

from abc import ABC, abstractmethod
import re


class Person(ABC):
    """Class abstrak yang menjadi induk bagi Klien dan Vendor."""

    def __init__(self, person_id: str, nama: str, telepon: str, email: str) -> None:
        self.person_id = person_id
        self.nama = nama
        self.telepon = telepon
        self.email = email

    @property
    def person_id(self) -> str:
        return self._person_id

    @person_id.setter
    def person_id(self, value: str) -> None:
        value = value.strip().upper()
        if not value:
            raise ValueError("ID orang tidak boleh kosong.")
        self._person_id = value

    @property
    def nama(self) -> str:
        return self._nama

    @nama.setter
    def nama(self, value: str) -> None:
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Nama minimal terdiri dari 3 karakter.")
        self._nama = value

    @property
    def telepon(self) -> str:
        return self._telepon

    @telepon.setter
    def telepon(self, value: str) -> None:
        value = value.strip()
        if not re.fullmatch(r"[0-9+\- ]{8,20}", value):
            raise ValueError("Format nomor telepon tidak valid.")
        self._telepon = value

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        value = value.strip().lower()
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value):
            raise ValueError("Format email tidak valid.")
        self._email = value

    def ubah_kontak(self, telepon: str, email: str) -> None:
        """Mengubah nomor telepon dan email sekaligus."""
        self.telepon = telepon
        self.email = email

    @abstractmethod
    def get_role(self) -> str:
        """Mengembalikan peran objek dalam sistem."""

    @abstractmethod
    def tampilkan_info(self) -> str:
        """Method polymorphic yang wajib diimplementasikan class turunan."""

    def to_dict(self) -> dict:
        """Mengubah data dasar Person menjadi dictionary."""
        return {
            "person_id": self.person_id,
            "nama": self.nama,
            "telepon": self.telepon,
            "email": self.email,
        }
