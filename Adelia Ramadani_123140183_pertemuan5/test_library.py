"""Unit test standar-library untuk Sistem Manajemen Perpustakaan."""

import unittest

from tugas_perpustakaan.library import Library
from tugas_perpustakaan.library_item import Book, LibraryItem, Magazine
from tugas_perpustakaan.member import Member


class TestLibraryItem(unittest.TestCase):
    """Menguji abstraksi, property, dan polymorphism item perpustakaan."""

    def setUp(self) -> None:
        self.book = Book("BK-001", "Clean Code", 2008, "Robert C. Martin", "Teknologi")
        self.magazine = Magazine("MG-001", "Sains Populer", 2026, "Februari", "Lentera")

    def test_abstract_class_tidak_bisa_diinstansiasi(self) -> None:
        """LibraryItem wajib dipakai melalui subclass konkret."""
        with self.assertRaises(TypeError):
            LibraryItem("X", "Tidak Boleh", 2026)  # type: ignore[abstract]

    def test_detail_polymorphism_dan_denda(self) -> None:
        """Dua subclass memberi detail dan tarif denda yang berbeda."""
        self.assertIn("Buku", self.book.get_detail())
        self.assertIn("Majalah", self.magazine.get_detail())
        self.assertEqual(self.book.hitung_denda(3), 6_000)
        self.assertEqual(self.magazine.hitung_denda(3), 3_000)

    def test_status_dipinjam_hanya_berubah_via_method(self) -> None:
        """Status private berubah aman melalui pinjam dan kembalikan."""
        self.assertFalse(self.book.is_dipinjam)
        self.book.pinjam()
        self.assertTrue(self.book.is_dipinjam)
        self.book.kembalikan()
        self.assertFalse(self.book.is_dipinjam)

    def test_item_tidak_bisa_dipinjam_dua_kali(self) -> None:
        """Status terkapsulasi menolak peminjaman ulang."""
        self.book.pinjam()
        with self.assertRaises(ValueError):
            self.book.pinjam()


class TestLibrary(unittest.TestCase):
    """Menguji penyimpanan koleksi, pencarian, dan transaksi Library."""

    def setUp(self) -> None:
        self.library = Library("Perpustakaan Test")
        self.book = Book("BK-001", "Laut Bercerita", 2017, "Leila S. Chudori", "Novel")
        self.magazine = Magazine("MG-001", "Sains Populer", 2026, "Februari", "Lentera")
        self.member = Member("AGT-001", "Adelia Ramadani")
        self.library.tambah_item(self.book)
        self.library.tambah_item(self.magazine)
        self.library.tambah_anggota(self.member)

    def test_tambah_item_duplikat_ditolak(self) -> None:
        """ID koleksi harus unik."""
        with self.assertRaises(ValueError):
            self.library.tambah_item(Book("BK-001", "Lain", 2020, "A", "B"))

    def test_cari_id_dan_judul(self) -> None:
        """Pencarian ID tepat dan judul parsial tidak peka kapital."""
        self.assertIs(self.library.cari_berdasarkan_id("bk-001"), self.book)
        hasil = self.library.cari_berdasarkan_judul("SAINS")
        self.assertEqual(hasil, (self.magazine,))

    def test_peminjaman_menyembunyikan_item_dari_katalog_tersedia(self) -> None:
        """Item dipinjam tercatat pada anggota dan tidak lagi tersedia."""
        item = self.library.pinjam_item("BK-001", "AGT-001")
        self.assertIs(item, self.book)
        self.assertTrue(item.is_dipinjam)
        self.assertEqual(self.member.pinjaman, (self.book,))
        self.assertEqual(self.library.daftar_item(hanya_tersedia=True), (self.magazine,))

    def test_pengembalian_memulihkan_item(self) -> None:
        """Pengembalian menghapus pinjaman dan memulihkan status tersedia."""
        self.library.pinjam_item("BK-001", "AGT-001")
        item = self.library.kembalikan_item("BK-001", "AGT-001")
        self.assertFalse(item.is_dipinjam)
        self.assertEqual(self.member.pinjaman, ())

    def test_anggota_atau_item_tidak_ditemukan_ditolak(self) -> None:
        """Transaksi menolak referensi yang tidak terdaftar."""
        with self.assertRaises(ValueError):
            self.library.pinjam_item("TIDAK-ADA", "AGT-001")
        with self.assertRaises(ValueError):
            self.library.pinjam_item("BK-001", "TIDAK-ADA")


if __name__ == "__main__":
    unittest.main(verbosity=2)
