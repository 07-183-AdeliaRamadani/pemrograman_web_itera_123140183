from pyramid.view import view_config
from pyramid_mahasiswa.models import Matakuliah
from .common import execute


@view_config(route_name="matakuliah_list", renderer="json")
def daftar(request):
    return execute(request, Matakuliah, "list", "matakuliah")


@view_config(route_name="matakuliah_detail", renderer="json")
def detail(request):
    return execute(request, Matakuliah, "detail", "matakuliah")


@view_config(route_name="matakuliah_add", renderer="json")
def tambah(request):
    return execute(request, Matakuliah, "add", "matakuliah")


@view_config(route_name="matakuliah_update", renderer="json")
def ubah(request):
    return execute(request, Matakuliah, "update", "matakuliah")


@view_config(route_name="matakuliah_delete", renderer="json")
def hapus(request):
    return execute(request, Matakuliah, "delete", "matakuliah")
