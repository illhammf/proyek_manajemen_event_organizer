"""Layanan penyimpanan data JSON."""

import json
from pathlib import Path


class DataManager:
    def __init__(self, file_path: str | Path) -> None:
        self.file_path = Path(file_path)

    def load(self) -> dict:
        if not self.file_path.exists():
            return {"klien": [], "vendor": [], "event": [], "pemesanan": []}
        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                return json.load(file)
        except json.JSONDecodeError as exc:
            raise ValueError("File JSON rusak atau tidak valid.") from exc

    def save(self, data: dict) -> None:
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
