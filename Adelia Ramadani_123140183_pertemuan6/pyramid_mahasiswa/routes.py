"""Pemetaan URL dan metode HTTP untuk kedua sumber daya."""


def includeme(config):
    config.add_route("home", "/")
    for resource in ("mahasiswa", "matakuliah"):
        base = f"/api/{resource}"
        config.add_route(f"{resource}_list", base, request_method="GET")
        config.add_route(f"{resource}_detail", base + "/{id}", request_method="GET")
        config.add_route(f"{resource}_add", base, request_method="POST")
        config.add_route(f"{resource}_update", base + "/{id}", request_method="PUT")
        config.add_route(f"{resource}_delete", base + "/{id}", request_method="DELETE")
