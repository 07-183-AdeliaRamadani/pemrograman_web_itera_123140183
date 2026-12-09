"""Uji CRUD, validasi, rollback dan migrasi melalui HTTP tanpa server eksternal."""

import os
import tempfile
import unittest
from pathlib import Path

from alembic import command
from alembic.config import Config
from webtest import TestApp

from pyramid_mahasiswa import main


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        db_path = Path(self.temp.name) / "test.sqlite"
        self.url = "sqlite:///" + db_path.as_posix()
        self.old_url = os.environ.get("DATABASE_URL")
        os.environ["DATABASE_URL"] = self.url
        config = Config(str(Path(__file__).resolve().parents[1] / "development.ini"))
        command.upgrade(config, "head")
        self.app = TestApp(main({}, **{"sqlalchemy.url": self.url}))

    def tearDown(self):
        self.app.app.registry.db_session_factory.kw["bind"].dispose()
        if self.old_url is None:
            os.environ.pop("DATABASE_URL", None)
        else:
            os.environ["DATABASE_URL"] = self.old_url
        self.temp.cleanup()

    def test_matakuliah_crud(self):
        body = {"kode_mk": "IF2110", "nama_mk": "Pemrograman Web", "sks": 3, "semester": 3}
        item = self.app.post_json("/api/matakuliah", body).json["matakuliah"]
        url = f"/api/matakuliah/{item['id']}"
        self.assertEqual(self.app.get(url).json["matakuliah"], item)
        self.assertEqual(len(self.app.get("/api/matakuliah").json["matakuliahs"]), 1)
        self.assertEqual(self.app.put_json(url, {"sks": 4}).json["matakuliah"]["sks"], 4)
        self.app.delete(url)
        self.app.get(url, status=404)

    def test_mahasiswa_crud(self):
        body = {"nim": "123140183", "nama": "Adelia Ramadani", "jurusan": "Informatika"}
        item = self.app.post_json("/api/mahasiswa", body).json["mahasiswa"]
        url = f"/api/mahasiswa/{item['id']}"
        self.assertEqual(self.app.get(url).json["mahasiswa"]["nama"], "Adelia Ramadani")
        self.assertEqual(len(self.app.get("/api/mahasiswa").json["mahasiswas"]), 1)
        self.assertEqual(self.app.put_json(url, {"jurusan": "Teknik Informatika"}).json["mahasiswa"]["jurusan"], "Teknik Informatika")
        self.app.delete(url)
        self.app.get(url, status=404)

    def test_validation_and_duplicate(self):
        url = "/api/matakuliah"
        body = {"kode_mk": "IF2110", "nama_mk": "Web", "sks": 3, "semester": 3}
        self.app.post_json(url, {"nama_mk": "Web"}, status=400)
        for value in (0, -1, True, "3", 1.5, None):
            self.app.post_json(url, {**body, "sks": value}, status=400)
        item = self.app.post_json(url, body).json["matakuliah"]
        self.app.post_json(url, body, status=400)
        self.app.put_json(f"{url}/{item['id']}", {"nama_mk": "Changed", "sks": 0}, status=400)
        self.assertEqual(self.app.get(f"{url}/{item['id']}").json["matakuliah"]["nama_mk"], "Web")

    def test_bad_json_and_invalid_dates(self):
        self.app.post("/api/mahasiswa", "{invalid", content_type="application/json", status=400)
        self.app.post_json("/api/mahasiswa", {"nim": "1", "nama": "A", "jurusan": "IF", "tanggal_lahir": "2020-02-30"}, status=400)
        self.app.get("/api/mahasiswa/bukan-angka", status=404)


if __name__ == "__main__":
    unittest.main(verbosity=2)
