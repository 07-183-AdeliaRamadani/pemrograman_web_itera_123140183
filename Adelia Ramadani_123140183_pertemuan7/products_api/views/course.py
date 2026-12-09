from pyramid.response import Response
from pyramid.view import view_config

from ..schemas.course import CourseCreateSchema, CourseSchema, CourseUpdateSchema
from ..services.course import CourseService
from .common import json_error, validated_body


@view_config(route_name="courses", request_method="GET", renderer="json")
def list_courses(request):
    return CourseSchema(many=True).dump(CourseService.list_active(request.dbsession))


@view_config(route_name="courses", request_method="POST", renderer="json")
def create_course(request):
    data, error = validated_body(request, CourseCreateSchema())
    if error is not None:
        return error
    if CourseService.get_by_code(request.dbsession, data["code"]):
        return json_error(400, {"code": ["Kode mata kuliah sudah digunakan"]})
    course = CourseService.create(request.dbsession, data)
    request.response.status = 201
    return CourseSchema().dump(course)


@view_config(route_name="course", request_method="GET", renderer="json")
def get_course(request):
    course = CourseService.get_active(request.dbsession, int(request.matchdict["id"]))
    if course is None:
        return json_error(404, {"id": ["Mata kuliah tidak ditemukan"]})
    return CourseSchema().dump(course)


@view_config(route_name="course", request_method="PUT", renderer="json")
def update_course(request):
    course = CourseService.get_active(request.dbsession, int(request.matchdict["id"]))
    if course is None:
        return json_error(404, {"id": ["Mata kuliah tidak ditemukan"]})
    data, error = validated_body(request, CourseUpdateSchema())
    if error is not None:
        return error
    return CourseSchema().dump(CourseService.update(request.dbsession, course, data))


@view_config(route_name="course", request_method="DELETE")
def delete_course(request):
    course = CourseService.get_active(request.dbsession, int(request.matchdict["id"]))
    if course is None:
        return json_error(404, {"id": ["Mata kuliah tidak ditemukan"]})
    if CourseService.has_active_assignments(request.dbsession, course.id):
        return json_error(409, {"course": ["Hapus tugas aktif terlebih dahulu"]})
    CourseService.delete(request.dbsession, course)
    return Response(status=204)
