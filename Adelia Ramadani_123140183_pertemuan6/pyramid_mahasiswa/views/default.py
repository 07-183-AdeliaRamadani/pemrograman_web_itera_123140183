from pyramid.view import view_config


@view_config(route_name="home", renderer="json")
def home(request):
    return {"aplikasi": "API Mahasiswa dan Matakuliah", "praktikan": "Adelia Ramadani",
            "nim": "123140183", "endpoints": ["/api/mahasiswa", "/api/matakuliah"]}
