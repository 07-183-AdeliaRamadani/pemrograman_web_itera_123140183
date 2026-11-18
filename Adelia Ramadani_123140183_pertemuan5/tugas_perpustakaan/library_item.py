"""Model item perpustakaan: abstraksi, inheritance, dan encapsulation."""

from __future__ import annotations

from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Abstract base class untuk setiap item yang dapat disimpan perpustakaan."""

    def __init__(self, item_id: str, judul: str, tahun_terbit: int) -> None:
        """Membuat item dengan identitas, judul, dan tahun terbit yang valid."""
        if not item_id.strip():
            raise ValueError("ID item wajib diisi.")
        if not judul.strip():
            raise ValueError("Judul item wajib diisi.")
        if tahun_terbit < 1000:
            raise ValueError("Tahun terbit tidak valid.")

        self._item_id = item_id.strip().upper()  # protected: dipakai subclass
        self._judul = judul.strip()
        self._tahun_terbit = tahun_terbit
        self.__dipinjam = False  # private: status hanya diubah melalui method

    @property
    def item_id(self) -> str:
        """Mengembalikan ID item yang tidak dapat diubah dari luar."""
        return self._item_id

    @property
    def judul(self) -> str:
        """Mengembalikan judul item."""
        return self._judul

    @property
    def tahun_terbit(self) -> int:
        """Mengembalikan tahun terbit item."""
        return self._tahun_terbit

    @property
    def is_dipinjam(self) -> bool:
        """Menyediakan status ketersediaan tanpa akses langsung ke atribut private."""
        return self.__dipinjam

    @property
    def status(self) -> str:
        """Mengubah status boolean menjadi teks yang mudah dibaca pengguna."""
        return "Dipinjam" if self.__dipinjam else "Tersedia"

    def pinjam(self) -> None:
        """Mengubah status item menjadi dipinjam jika masih tersedia.

        Raises:
            ValueError: Jika item sudah sedang dipinjam.
        """
        if self.__dipinjam:
            raise ValueError(f"Item '{self._judul}' sedang dipinjam.")
        self.__dipinjam = True

    def kembalikan(self) -> None:
        """Mengubah status item menjadi tersedia kembali.

        Raises:
            ValueError: Jika item belum pernah dipinjam.
        """
        if not self.__dipinjam:
            raise ValueError(f"Item '{self._judul}' belum dipinjam.")
        self.__dipinjam = False

    @abstractmethod
    def get_detail(self) -> str:
        """Mengembalikan detail khas item; wajib dioverride subclass."""

    @abstractmethod
    def hitung_denda(self, hari_terlambat: int) -> int:
        """Menghitung denda keterlambatan; aturan berbeda untuk tiap jenis item."""

    def __str__(self) -> str:
        """Menampilkan ringkasan umum suatu item pada katalog."""
        return f"[{self.item_id}] {self.judul} ({self.tahun_terbit}) - {self.status}"


class Book(LibraryItem):
    """Item buku yang memiliki penulis, genre, dan tarif denda harian."""

    DENDA_PER_HARI = 2_000

    def __init__(
        self, item_id: str, judul: str, tahun_terbit: int, penulis: str, genre: str
    ) -> None:
        """Membuat buku dan menginisialisasi atribut dari parent class."""
        super().__init__(item_id, judul, tahun_terbit)
        self.penulis = penulis.strip()
        self.genre = genre.strip()

    def get_detail(self) -> str:
        """Mengembalikan detail khusus buku sebagai implementasi polymorphism."""
        return f"Buku | Penulis: {self.penulis} | Genre: {self.genre}"

    def hitung_denda(self, hari_terlambat: int) -> int:
        """Menghitung denda buku Rp2.000 untuk setiap hari keterlambatan."""
        return max(0, hari_terlambat) * self.DENDA_PER_HARI


class Magazine(LibraryItem):
    """Item majalah yang mempunyai edisi dan penerbit."""

    DENDA_PER_HARI = 1_000

    def __init__(
        self,
        item_id: str,
        judul: str,
        tahun_terbit: int,
        edisi: str,
        penerbit: str,
    ) -> None:
        """Membuat majalah dengan data edisi dan penerbit."""
        super().__init__(item_id, judul, tahun_terbit)
        self.edisi = edisi.strip()
        self.penerbit = penerbit.strip()

    def get_detail(self) -> str:
        """Mengembalikan detail khusus majalah sebagai implementasi polymorphism."""
        return f"Majalah | Edisi: {self.edisi} | Penerbit: {self.penerbit}"

    def hitung_denda(self, hari_terlambat: int) -> int:
        """Menghitung denda majalah Rp1.000 untuk setiap hari keterlambatan."""
        return max(0, hari_terlambat) * self.DENDA_PER_HARI
