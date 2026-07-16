"""Fungsi kecil untuk menjaga input CLI tetap aman dan mudah dibaca."""


def input_tidak_kosong(pesan: str) -> str:
    while True:
        nilai = input(pesan).strip()
        if nilai:
            return nilai
        print("Input tidak boleh kosong.")


def input_int(pesan: str, minimum: int = 1) -> int:
    while True:
        try:
            nilai = int(input(pesan))
            if nilai < minimum:
                raise ValueError
            return nilai
        except ValueError:
            print(f"Masukkan bilangan bulat minimal {minimum}.")


def input_float(pesan: str, minimum: float = 0.0) -> float:
    while True:
        try:
            nilai = float(input(pesan))
            if nilai < minimum:
                raise ValueError
            return nilai
        except ValueError:
            print(f"Masukkan angka minimal {minimum}.")
