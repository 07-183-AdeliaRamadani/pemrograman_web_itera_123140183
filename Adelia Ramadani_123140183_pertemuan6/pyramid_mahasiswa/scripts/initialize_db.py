"""Tambahkan data awal tanpa menghapus tabel atau menduplikasi kode."""

import os
import sys

from pyramid.paster import get_appsettings
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from pyramid_mahasiswa.models import Matakuliah


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Gunakan: python -m pyramid_mahasiswa.scripts.initialize_db development.ini")
    settings = get_appsettings(sys.argv[1])
    engine = create_engine(os.environ.get("DATABASE_URL") or settings["sqlalchemy.url"])
    entries = [
        ("IF2110", "Pemrograman Web", 3, 3),
        ("IF2120", "Basis Data", 3, 3),
        ("IF3140", "Rekayasa Perangkat Lunak", 3, 5),
    ]
    with Session(engine) as session, session.begin():
        for kode, nama, sks, semester in entries:
            if session.scalar(select(Matakuliah).where(Matakuliah.kode_mk == kode)) is None:
                session.add(Matakuliah(kode_mk=kode, nama_mk=nama, sks=sks, semester=semester))
                print(f"Menambahkan {kode} - {nama}")
            else:
                print(f"Melewati {kode}: sudah ada")
    engine.dispose()


if __name__ == "__main__":
    main()
