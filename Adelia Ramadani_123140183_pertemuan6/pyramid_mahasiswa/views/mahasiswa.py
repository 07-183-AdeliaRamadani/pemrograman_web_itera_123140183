from pyramid.view import view_config
from pyramid_mahasiswa.models import Mahasiswa
from .common import execute


@view_config(route_name="mahasiswa_list", renderer="json")
def daftar(request):
    return execute(request, Mahasiswa, "list", "mahasiswa")


@view_config(route_name="mahasiswa_detail", renderer="json")
def detail(request):
    return execute(request, Mahasiswa, "detail", "mahasiswa")


@view_config(route_name="mahasiswa_add", renderer="json")
def tambah(request):
    return execute(request, Mahasiswa, "add", "mahasiswa")


@view_config(route_name="mahasiswa_update", renderer="json")
def ubah(request):
    return execute(request, Mahasiswa, "update", "mahasiswa")


@view_config(route_name="mahasiswa_delete", renderer="json")
def hapus(request):
    return execute(request, Mahasiswa, "delete", "mahasiswa")
