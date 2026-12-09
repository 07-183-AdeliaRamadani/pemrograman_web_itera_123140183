"""Implementasi CRUD bersama, validasi, dan pengelolaan transaksi."""

from datetime import date

from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from pyramid_mahasiswa.models import Mahasiswa, Matakuliah


def error(message, status=400):
    response = HTTPBadRequest if status == 400 else HTTPNotFound
    return response(json_body={"error": message})


def validate(model, data, partial=False):
    """Validasi seluruh data sebelum mengubah objek dalam transaksi."""
    if not isinstance(data, dict):
        raise ValueError("Body JSON harus berupa objek.")
    required = ("nim", "nama", "jurusan") if model is Mahasiswa else (
        "kode_mk", "nama_mk", "sks", "semester")
    optional = ("tanggal_lahir", "alamat") if model is Mahasiswa else ()
    allowed = set(required + optional)
    if set(data) - allowed:
        raise ValueError("Field tidak dikenal: " + ", ".join(sorted(set(data) - allowed)))
    result = {}
    for field in required:
        if field not in data:
            if not partial:
                raise ValueError(f"Field {field} wajib diisi!")
            continue
        value = data[field]
        if field in ("sks", "semester"):
            if type(value) is not int or not 0 < value <= 2147483647:
                raise ValueError(f"Field {field} harus berupa integer positif.")
            result[field] = value
        else:
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"Field {field} wajib berupa teks tidak kosong.")
            result[field] = value.strip()
    if "alamat" in data:
        value = data["alamat"]
        if value is not None and not isinstance(value, str):
            raise ValueError("Alamat harus berupa teks atau null.")
        result["alamat"] = value.strip() if isinstance(value, str) else None
    if "tanggal_lahir" in data:
        value = data["tanggal_lahir"]
        if value in (None, ""):
            result["tanggal_lahir"] = None
        else:
            try:
                if not isinstance(value, str) or len(value) != 10:
                    raise ValueError
                result["tanggal_lahir"] = date.fromisoformat(value)
            except ValueError:
                raise ValueError("Format tanggal lahir harus YYYY-MM-DD.") from None
    return result


def find(session, model, raw_id):
    """Ambil item berdasarkan ID positif; nilai tidak valid dianggap tidak ditemukan."""
    try:
        item_id = int(raw_id)
        if not 0 < item_id <= 2147483647:
            return None
    except (ValueError, TypeError):
        return None
    return session.get(model, item_id)


def execute(request, model, action, key):
    """Setiap request memakai session sendiri; kegagalan transaksi di-rollback."""
    data = None
    if action in ("add", "update"):
        try:
            data = validate(model, request.json_body, partial=action == "update")
        except (ValueError, TypeError, UnicodeDecodeError) as exc:
            return error(str(exc) or "Body JSON tidak valid.")
    try:
        with request.registry.db_session_factory() as session, session.begin():
            if action == "list":
                return {key + "s": [x.to_dict() for x in session.scalars(select(model).order_by(model.id))]}
            if action == "add":
                item = model(**data)
                session.add(item)
                session.flush()
                return {"success": True, key: item.to_dict()}
            item = find(session, model, request.matchdict["id"])
            if item is None:
                return error(f"{key.capitalize()} dengan ID {request.matchdict['id']} tidak ditemukan", 404)
            if action == "detail":
                return {key: item.to_dict()}
            if action == "update":
                for field, value in data.items():
                    setattr(item, field, value)
                session.flush()
                return {"success": True, key: item.to_dict()}
            session.delete(item)
            return {"success": True, "message": f"{key.capitalize()} dengan ID {item.id} berhasil dihapus"}
    except IntegrityError:
        return error("NIM atau kode mata kuliah sudah digunakan atau data tidak valid.")
