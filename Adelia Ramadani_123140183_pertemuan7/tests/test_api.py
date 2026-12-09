def create_course(app, code="IF9001"):
    return app.post_json(
        "/api/v1/courses",
        {"code": code, "name": "Praktikum Web", "semester": 3},
        status=201,
    ).json


def test_course_crud_and_duplicate_code(app):
    course = create_course(app)
    course_id = course["id"]
    assert course["created_at"]
    assert app.get("/api/v1/courses").json[0]["code"] == "IF9001"
    assert app.get(f"/api/v1/courses/{course_id}").json["name"] == "Praktikum Web"
    assert app.post_json(
        "/api/v1/courses",
        {"code": "IF9001", "name": "Duplikat", "semester": 3},
        status=400,
    ).json["errors"]["code"]
    updated = app.put_json(
        f"/api/v1/courses/{course_id}", {"name": "Pemrograman Web"}
    ).json
    assert updated["name"] == "Pemrograman Web"
    assert updated["code"] == "IF9001"
    app.delete(f"/api/v1/courses/{course_id}", status=204)
    app.get(f"/api/v1/courses/{course_id}", status=404)
    assert app.get("/api/v1/courses").json == []


def test_course_validation(app):
    response = app.post_json(
        "/api/v1/courses",
        {"code": "X", "name": "A", "semester": 0},
        status=400,
    )
    assert set(response.json["errors"]) == {"code", "name", "semester"}
    assert app.get("/api/v1/courses").json == []


def test_assignment_crud_and_relationship(app):
    course_id = create_course(app)["id"]
    assignment = app.post_json(
        "/api/v1/assignments",
        {"course_id": course_id, "title": "Laporan praktikum", "due_date": "2026-12-20"},
        status=201,
    ).json
    assignment_id = assignment["id"]
    assert assignment["course_id"] == course_id
    assert app.get("/api/v1/assignments").json[0]["title"] == "Laporan praktikum"
    assert app.get(f"/api/v1/assignments/{assignment_id}").json["is_done"] is False
    assert app.put_json(
        f"/api/v1/assignments/{assignment_id}", {"is_done": True}
    ).json["is_done"] is True
    assert app.delete(f"/api/v1/courses/{course_id}", status=409).json["errors"]
    app.delete(f"/api/v1/assignments/{assignment_id}", status=204)
    app.get(f"/api/v1/assignments/{assignment_id}", status=404)
    app.delete(f"/api/v1/courses/{course_id}", status=204)


def test_assignment_validation_and_cors(app):
    response = app.post_json(
        "/api/v1/assignments", {"course_id": 999, "title": "Tugas"}, status=400
    )
    assert "course_id" in response.json["errors"]
    response = app.post_json(
        "/api/v1/assignments", {"course_id": 0, "title": "X"}, status=400
    )
    assert set(response.json["errors"]) == {"course_id", "title"}
    assert app.options("/api/v1/assignments", status=204).headers["Access-Control-Allow-Origin"] == "*"
