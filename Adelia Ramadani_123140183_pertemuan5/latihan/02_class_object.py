"""Contoh class attribute, instance attribute, dan dunder method."""


class Mahasiswa:
    """Merepresentasikan mahasiswa dengan daftar mata kuliah mandiri."""

    universitas = "Institut Teknologi Sumatera"
    total_terdaftar = 0

    def __init__(self, nama: str, nim: str, ipk: float = 0.0) -> None:
        self.nama = nama
        self.nim = nim
        self.ipk = ipk
        self.daftar_matkul: list[str] = []
        Mahasiswa.total_terdaftar += 1

    def tambah_matkul(self, mata_kuliah: str) -> None:
        """Menambah mata kuliah pada objek mahasiswa ini."""
        self.daftar_matkul.append(mata_kuliah)

    def __str__(self) -> str:
        return f"Mahasiswa: {self.nama} ({self.nim}) | IPK {self.ipk:.2f}"

    def __repr__(self) -> str:
        return f"Mahasiswa(nama={self.nama!r}, nim={self.nim!r}, ipk={self.ipk!r})"


if __name__ == "__main__":
    adelia = Mahasiswa("Adelia Ramadani", "123140183", 3.80)
    jana = Mahasiswa("Jana Rohman Wasiso", "123140046", 3.65)
    adelia.tambah_matkul("Pemrograman Web")
    print("Total mahasiswa:", Mahasiswa.total_terdaftar)
    print(adelia)
    print(repr(jana))
    print("Matkul Adelia:", adelia.daftar_matkul)
