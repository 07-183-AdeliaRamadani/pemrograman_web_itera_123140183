"""Membandingkan data mahasiswa prosedural dengan model OOP."""


def perbarui_ipk_prosedural(data: dict[str, object], ipk_baru: float) -> None:
    """Memperbarui IPK pada dictionary bila nilainya valid."""
    if 0 <= ipk_baru <= 4:
        data["ipk"] = ipk_baru


class Mahasiswa:
    """Membungkus identitas dan perilaku mahasiswa dalam satu class."""

    def __init__(self, nama: str, nim: str, ipk: float) -> None:
        self.nama = nama
        self.nim = nim
        self.ipk = ipk

    def update_ipk(self, ipk_baru: float) -> bool:
        """Memperbarui IPK jika berada pada rentang 0 sampai 4."""
        if 0 <= ipk_baru <= 4:
            self.ipk = ipk_baru
            return True
        return False

    def profil(self) -> str:
        """Menyajikan profil OOP ringkas."""
        return f"[OOP] {self.nama} ({self.nim}) | IPK: {self.ipk:.2f}"


if __name__ == "__main__":
    prosedural = {"nama": "Adelia Ramadani", "nim": "123140183", "ipk": 3.70}
    print(f"[Prosedural] {prosedural['nama']} | IPK: {prosedural['ipk']}")
    perbarui_ipk_prosedural(prosedural, 3.80)
    print(f"[Prosedural] {prosedural['nama']} | IPK: {prosedural['ipk']}")

    mahasiswa = Mahasiswa("Adelia Ramadani", "123140183", 3.70)
    mahasiswa.update_ipk(3.80)
    print(mahasiswa.profil())
