from sqlalchemy import Column, Date, Integer, Text

from .meta import Base


class Mahasiswa(Base):
    """Data mahasiswa dengan NIM unik."""

    __tablename__ = "mahasiswa"
    id = Column(Integer, primary_key=True)
    nim = Column(Text, nullable=False, unique=True)
    nama = Column(Text, nullable=False)
    jurusan = Column(Text, nullable=False)
    tanggal_lahir = Column(Date, nullable=True)
    alamat = Column(Text, nullable=True)

    def to_dict(self):
        return {
            "id": self.id, "nim": self.nim, "nama": self.nama,
            "jurusan": self.jurusan,
            "tanggal_lahir": self.tanggal_lahir.isoformat() if self.tanggal_lahir else None,
            "alamat": self.alamat,
        }
