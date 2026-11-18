"""Demonstrasi seluruh fungsionalitas Sistem Manajemen Perpustakaan."""

from __future__ import annotations

from tugas_perpustakaan.library import Library
from tugas_perpustakaan.library_item import Book, LibraryItem, Magazine
from tugas_perpustakaan.member import Member


def rupiah(nominal: int) -> str:
    """Memformat nominal integer sebagai mata uang rupiah sederhana."""
    return f"Rp{nominal:,.0f}".replace(",", ".")


def tampilkan_katalog(judul: str, items: tuple[LibraryItem, ...]) -> None:
    """Mencetak katalog item memakai antarmuka polymorphic yang seragam."""
    print(f"\n{judul}")
    print("-" * 72)
    if not items:
        print("Tidak ada item yang dapat ditampilkan.")
        return
    for nomor, item in enumerate(items, start=1):
        print(f"{nomor}. {item}")
        print(f"   {item.get_detail()}")


def demo_perpustakaan() -> None:
    """Menjalankan alur tambah, tampil, cari, pinjam, denda, dan kembali."""
    perpustakaan = Library("Perpustakaan Lentera ITERA")
    adelia = Member("AGT-001", "Adelia Ramadani")
    perpustakaan.tambah_anggota(adelia)

    koleksi = (
        Book("BK-001", "Laut Bercerita", 2017, "Leila S. Chudori", "Novel"),
        Book("BK-002", "Clean Code", 2008, "Robert C. Martin", "Teknologi"),
        Magazine("MG-001", "National Geographic Indonesia", 2026, "Edisi Januari", "Kompas Gramedia"),
        Magazine("MG-002", "Sains Populer", 2026, "Edisi Februari", "Lentera Sains"),
    )

    print("=" * 72)
    print("      SISTEM MANAJEMEN PERPUSTAKAAN - PRAKTIKUM PYTHON OOP")
    print("=" * 72)
    print("\n[1] Menambahkan item ke perpustakaan")
    for item in koleksi:
        perpustakaan.tambah_item(item)
        print(f"+ Ditambahkan: {item.item_id} - {item.judul}")

    tampilkan_katalog("[2] Katalog seluruh koleksi", perpustakaan.daftar_item())

    print("\n[3] Pencarian berdasarkan ID dan judul")
    item_id = perpustakaan.cari_berdasarkan_id("BK-002")
    print(f"Cari ID BK-002 : {item_id}")
    hasil_judul = perpustakaan.cari_berdasarkan_judul("sains")
    print(f"Cari judul 'sains' : {len(hasil_judul)} hasil")
    for item in hasil_judul:
        print(f"- {item.judul} ({item.get_detail()})")

    print("\n[4] Peminjaman dan encapsulation status")
    dipinjam = perpustakaan.pinjam_item("BK-001", "AGT-001")
    print(f"{adelia.nama} meminjam: {dipinjam.judul}")
    print(f"Status BK-001 melalui property is_dipinjam: {dipinjam.is_dipinjam}")
    print(f"Pinjaman anggota: {adelia}")

    tampilkan_katalog("[5] Katalog item yang masih tersedia", perpustakaan.daftar_item(hanya_tersedia=True))

    print("\n[6] Polymorphism perhitungan denda (telat 3 hari)")
    for item in (koleksi[0], koleksi[2]):
        print(f"{item.judul:<34} -> {rupiah(item.hitung_denda(3))}")

    print("\n[7] Pengembalian item")
    dikembalikan = perpustakaan.kembalikan_item("BK-001", "AGT-001")
    print(f"{dikembalikan.judul} dikembalikan. Status sekarang: {dikembalikan.status}")
    print("=" * 72)


if __name__ == "__main__":
    demo_perpustakaan()
