"""Eksplorasi prinsip bahwa setiap nilai Python adalah objek."""


def salam() -> str:
    """Mengembalikan teks salam untuk menunjukkan fungsi juga sebuah objek."""
    return "Halo dari fungsi!"


if __name__ == "__main__":
    angka = 42
    pesan = "Praktikum Pemrograman Web ITERA"
    daftar_nilai = [85, 90, 78]

    print("Tipe angka       :", type(angka), "| Class:", angka.__class__)
    print("Tipe pesan       :", type(pesan), "| Class:", pesan.__class__)
    print("Tipe daftar nilai:", type(daftar_nilai), "| Class:", daftar_nilai.__class__)
    print("Pesan huruf besar:", pesan.upper())
    print("Tipe fungsi salam:", type(salam))
