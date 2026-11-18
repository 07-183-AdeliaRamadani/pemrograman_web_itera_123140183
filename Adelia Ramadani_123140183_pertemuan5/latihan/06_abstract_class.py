"""Contoh abstract class dengan implementasi bangun datar."""

from abc import ABC, abstractmethod
from math import pi


class Shape(ABC):
    """Kontrak abstrak bangun datar."""

    @abstractmethod
    def luas(self) -> float:
        """Menghitung luas bangun datar."""

    @abstractmethod
    def keliling(self) -> float:
        """Menghitung keliling bangun datar."""


class Lingkaran(Shape):
    """Implementasi konkret Shape untuk lingkaran."""

    def __init__(self, jari_jari: float) -> None:
        self.jari_jari = jari_jari

    def luas(self) -> float:
        return pi * self.jari_jari**2

    def keliling(self) -> float:
        return 2 * pi * self.jari_jari


if __name__ == "__main__":
    lingkaran = Lingkaran(7)
    print(f"Luas lingkaran: {lingkaran.luas():.2f}")
    print(f"Keliling lingkaran: {lingkaran.keliling():.2f}")
