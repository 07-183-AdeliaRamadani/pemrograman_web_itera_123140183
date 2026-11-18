"""Manajer koleksi dan transaksi sistem perpustakaan."""

from __future__ import annotations

from .library_item import LibraryItem
from .member import Member


class Library:
    """Mengelola koleksi dan anggota melalui atribut private."""

    def __init__(self, nama: str) -> None:
        """Membuat perpustakaan dengan koleksi dan daftar anggota kosong."""
        self.nama = nama.strip()
        self.__koleksi: list[LibraryItem] = []
        self.__anggota: dict[str, Member] = {}

    @property
    def jumlah_item(self) -> int:
        """Mengembalikan jumlah total item koleksi."""
        return len(self.__koleksi)

    def tambah_item(self, item: LibraryItem) -> None:
        """Menambahkan item unik ke koleksi.

        Raises:
            ValueError: Jika ID item telah terdaftar.
        """
        if self.cari_berdasarkan_id(item.item_id) is not None:
            raise ValueError(f"ID item '{item.item_id}' sudah terdaftar.")
        self.__koleksi.append(item)

    def daftar_item(self, hanya_tersedia: bool = False) -> tuple[LibraryItem, ...]:
        """Mengembalikan koleksi seluruh item atau hanya item tersedia."""
        if hanya_tersedia:
            return tuple(item for item in self.__koleksi if not item.is_dipinjam)
        return tuple(self.__koleksi)

    def cari_berdasarkan_id(self, item_id: str) -> LibraryItem | None:
        """Mencari satu item dengan ID tanpa membedakan huruf besar-kecil."""
        target = item_id.strip().upper()
        return next((item for item in self.__koleksi if item.item_id == target), None)

    def cari_berdasarkan_judul(self, kata_kunci: str) -> tuple[LibraryItem, ...]:
        """Mencari seluruh judul yang memuat kata kunci secara case-insensitive."""
        target = kata_kunci.strip().casefold()
        return tuple(item for item in self.__koleksi if target in item.judul.casefold())

    def daftar_anggota(self) -> tuple[Member, ...]:
        """Mengembalikan daftar anggota sebagai tuple agar koleksi internal aman."""
        return tuple(self.__anggota.values())

    def tambah_anggota(self, anggota: Member) -> None:
        """Menambahkan anggota unik berdasarkan ID.

        Raises:
            ValueError: Jika ID anggota sudah ada.
        """
        if anggota.member_id in self.__anggota:
            raise ValueError(f"ID anggota '{anggota.member_id}' sudah terdaftar.")
        self.__anggota[anggota.member_id] = anggota

    def pinjam_item(self, item_id: str, member_id: str) -> LibraryItem:
        """Mencatat transaksi pinjam dan mengubah status item secara aman.

        Raises:
            ValueError: Jika item atau anggota tidak ditemukan maupun item tidak tersedia.
        """
        item = self.cari_berdasarkan_id(item_id)
        anggota = self.__anggota.get(member_id.strip().upper())
        if item is None:
            raise ValueError(f"Item dengan ID '{item_id}' tidak ditemukan.")
        if anggota is None:
            raise ValueError(f"Anggota dengan ID '{member_id}' tidak ditemukan.")
        item.pinjam()
        anggota.tambah_pinjaman(item)
        return item

    def kembalikan_item(self, item_id: str, member_id: str) -> LibraryItem:
        """Mencatat pengembalian dan mengubah status item menjadi tersedia.

        Raises:
            ValueError: Jika item atau anggota tidak ditemukan maupun catatan tidak sesuai.
        """
        item = self.cari_berdasarkan_id(item_id)
        anggota = self.__anggota.get(member_id.strip().upper())
        if item is None or anggota is None:
            raise ValueError("Item atau anggota tidak ditemukan.")
        anggota.hapus_pinjaman(item)
        item.kembalikan()
        return item
