"""Model anggota untuk transaksi peminjaman perpustakaan."""

from __future__ import annotations

from .library_item import LibraryItem


class Member:
    """Menyimpan identitas anggota dan koleksi item yang sedang dipinjam."""

    def __init__(self, member_id: str, nama: str) -> None:
        """Membuat anggota dengan ID dan nama yang wajib diisi."""
        if not member_id.strip() or not nama.strip():
            raise ValueError("ID dan nama anggota wajib diisi.")
        self.member_id = member_id.strip().upper()
        self.nama = nama.strip()
        self.__pinjaman: list[LibraryItem] = []

    @property
    def pinjaman(self) -> tuple[LibraryItem, ...]:
        """Memberikan salinan immutable daftar pinjaman (encapsulation)."""
        return tuple(self.__pinjaman)

    def tambah_pinjaman(self, item: LibraryItem) -> None:
        """Mencatat item yang sukses dipinjam anggota."""
        self.__pinjaman.append(item)

    def hapus_pinjaman(self, item: LibraryItem) -> None:
        """Menghapus catatan item setelah dikembalikan.

        Raises:
            ValueError: Jika item tidak tercatat pada pinjaman anggota.
        """
        if item not in self.__pinjaman:
            raise ValueError("Item bukan bagian dari pinjaman anggota ini.")
        self.__pinjaman.remove(item)

    def __str__(self) -> str:
        """Menyajikan ringkasan anggota dan jumlah pinjamannya."""
        return f"{self.nama} ({self.member_id}) - {len(self.__pinjaman)} item dipinjam"
