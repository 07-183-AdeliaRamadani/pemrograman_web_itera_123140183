"""Contoh inheritance dan method overriding pada kendaraan."""


class Kendaraan:
    """Superclass kendaraan dengan perilaku dasar bergerak."""

    def __init__(self, merek: str) -> None:
        self.merek = merek

    def bergerak(self) -> str:
        """Mengembalikan perilaku umum kendaraan."""
        return f"{self.merek} sedang bergerak."


class MobilListrik(Kendaraan):
    """Subclass kendaraan yang menggunakan energi listrik."""

    def __init__(self, merek: str, kapasitas_baterai: int) -> None:
        super().__init__(merek)
        self.kapasitas_baterai = kapasitas_baterai

    def bergerak(self) -> str:
        """Mengoverride perilaku bergerak kendaraan umum."""
        return f"{self.merek} melaju senyap dengan baterai {self.kapasitas_baterai} kWh."


if __name__ == "__main__":
    kendaraan = Kendaraan("Kendaraan Umum")
    mobil = MobilListrik("Hyundai", 77)
    print(kendaraan.bergerak())
    print(mobil.bergerak())
    print("mobil adalah Kendaraan:", isinstance(mobil, Kendaraan))
