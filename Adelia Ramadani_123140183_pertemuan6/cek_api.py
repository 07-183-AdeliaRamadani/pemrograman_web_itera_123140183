"""Uji semua endpoint HTTP pada server lokal yang sedang berjalan.

Membuat data tes unik dan menghapus hanya data yang dibuat oleh skrip ini.
Jalankan di terminal kedua: python cek_api.py
"""

import json
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from uuid import uuid4

BASE = "http://127.0.0.1:6543"


def request(method, path, body=None):
    data = None if body is None else json.dumps(body).encode("utf-8")
    req = Request(BASE + path, data=data, method=method,
                  headers={"Content-Type": "application/json"})
    try:
        with urlopen(req, timeout=10) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        return exc.code, json.loads(exc.read().decode("utf-8"))


def check(method, path, expected, body=None):
    status, result = request(method, path, body)
    if status != expected:
        raise RuntimeError(f"{method} {path}: seharusnya {expected}, mendapat {status}: {result}")
    print(f"{method:<6} {path:<30} -> {status} OK")
    print("       " + json.dumps(result, ensure_ascii=False))
    return result


def main():
    suffix = uuid4().hex[:12]
    cases = [
        ("mahasiswa", {"nim": "TES-" + suffix, "nama": "Adelia Ramadani",
                       "jurusan": "Teknik Informatika"}, {"jurusan": "Informatika"}),
        ("matakuliah", {"kode_mk": "TES-" + suffix, "nama_mk": "Pemrograman Web",
                        "sks": 3, "semester": 3}, {"sks": 4}),
    ]
    cleanup = []
    try:
        for resource, body, changes in cases:
            path = "/api/" + resource
            print(f"\n=== PENGUJIAN {resource.upper()} ===")
            check("GET", path, 200)
            check("POST", path, 400, {})
            created = check("POST", path, 200, body)[resource]
            item_path = f"{path}/{created['id']}"
            cleanup.append(item_path)
            check("GET", item_path, 200)
            check("PUT", item_path, 200, changes)
            check("DELETE", item_path, 200)
            cleanup.remove(item_path)
            check("GET", item_path, 404)
        print("\nSemua pengujian endpoint berhasil.")
    finally:
        for path in cleanup:
            try:
                request("DELETE", path)
                print(f"Data uji dibersihkan: {path}")
            except (URLError, OSError, ValueError) as exc:
                print(f"Gagal membersihkan data uji {path}: {exc}")


if __name__ == "__main__":
    try:
        main()
    except (URLError, OSError, RuntimeError, ValueError) as exc:
        print(f"Pengujian gagal: {exc}", file=sys.stderr)
        sys.exit(1)
