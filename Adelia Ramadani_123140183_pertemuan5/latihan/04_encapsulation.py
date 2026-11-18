"""Contoh protected, private, dan property decorator."""


class Rekening:
    """Menyembunyikan saldo private agar hanya berubah lewat method tervalidasi."""

    def __init__(self, pemilik: str, saldo_awal: int) -> None:
        self.pemilik = pemilik
        self._nomor_masked = "****-0183"  # protected convention
        self.__saldo = max(0, saldo_awal)  # private name mangling

    @property
    def saldo(self) -> int:
        """Membaca saldo tanpa menyediakan setter langsung."""
        return self.__saldo

    def setor(self, nominal: int) -> None:
        """Menambahkan saldo positif."""
        if nominal <= 0:
            raise ValueError("Nominal setoran harus positif.")
        self.__saldo += nominal

    def tarik(self, nominal: int) -> bool:
        """Mengurangi saldo jika dana mencukupi."""
        if 0 < nominal <= self.__saldo:
            self.__saldo -= nominal
            return True
        return False


if __name__ == "__main__":
    rekening = Rekening("Adelia Ramadani", 100_000)
    rekening.setor(50_000)
    print("Saldo setelah setor:", rekening.saldo)
    print("Tarik Rp80.000 berhasil:", rekening.tarik(80_000))
    print("Saldo akhir:", rekening.saldo)
