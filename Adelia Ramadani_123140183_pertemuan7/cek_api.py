"""Uji HTTP langsung terhadap server PostgreSQL yang sedang berjalan."""

import json
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from uuid import uuid4

BASE_URL = "http://127.0.0.1:6544"


def call(method, path, data=None, expected=200):
    payload = json.dumps(data).encode("utf-8") if data is not None else None
    request = Request(
        BASE_URL + path,
        data=payload,
        headers={"Content-Type": "application/json"},
        method=method,
    )
    try:
        with urlopen(request, timeout=10) as response:
            status, raw = response.status, response.read()
    except HTTPError as error:
        status, raw = error.code, error.read()
    body = json.loads(raw) if raw else None
    print(f"{method:<7} {path:<31} -> {status}")
    if body is not None:
        print("  " + json.dumps(body, ensure_ascii=False))
    assert status == expected, f"Diharapkan {expected}, diterima {status}"
    return body


def main():
    suffix = uuid4().hex[:8].upper()
    course_id = None
    assignment_id = None
    try:
        print("=== MATA KULIAH ===")
        call("GET", "/api/v1/courses")
        call("POST", "/api/v1/courses", {"code": "X"}, 400)
        course = call(
            "POST", "/api/v1/courses",
            {"code": "TES-" + suffix, "name": "Kuliah Adelia", "semester": 3}, 201,
        )
        course_id = course["id"]
        call("POST", "/api/v1/courses", {"code": "TES-" + suffix, "name": "Duplikat", "semester": 3}, 400)
        call("GET", f"/api/v1/courses/{course_id}")
        call("PUT", f"/api/v1/courses/{course_id}", {"name": "Kuliah Adelia Diperbarui"})

        print("\n=== TUGAS KULIAH DAN RELASI ===")
        call("GET", "/api/v1/assignments")
        call("POST", "/api/v1/assignments", {"course_id": 999999, "title": "Tidak ada kuliah"}, 400)
        assignment = call(
            "POST", "/api/v1/assignments",
            {"course_id": course_id, "title": "Laporan Adelia", "due_date": "2026-12-20"}, 201,
        )
        assignment_id = assignment["id"]
        call("GET", f"/api/v1/assignments/{assignment_id}")
        call("PUT", f"/api/v1/assignments/{assignment_id}", {"is_done": True})
        call("DELETE", f"/api/v1/courses/{course_id}", expected=409)
        call("DELETE", f"/api/v1/assignments/{assignment_id}", expected=204)
        assignment_id = None
        call("GET", f"/api/v1/assignments/{assignment['id']}", expected=404)
        call("DELETE", f"/api/v1/courses/{course_id}", expected=204)
        course_id = None
        call("GET", f"/api/v1/courses/{course['id']}", expected=404)
        print("\nSemua pengujian endpoint berhasil.")
    finally:
        if assignment_id is not None:
            call("DELETE", f"/api/v1/assignments/{assignment_id}", expected=204)
        if course_id is not None:
            call("DELETE", f"/api/v1/courses/{course_id}", expected=204)


if __name__ == "__main__":
    main()
