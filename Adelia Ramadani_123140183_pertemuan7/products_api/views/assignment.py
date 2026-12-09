from pyramid.response import Response
from pyramid.view import view_config

from ..schemas.assignment import (
    AssignmentCreateSchema,
    AssignmentSchema,
    AssignmentUpdateSchema,
)
from ..services.assignment import AssignmentService
from ..services.course import CourseService
from .common import json_error, validated_body


@view_config(route_name="assignments", request_method="GET", renderer="json")
def list_assignments(request):
    return AssignmentSchema(many=True).dump(
        AssignmentService.list_active(request.dbsession)
    )


@view_config(route_name="assignments", request_method="POST", renderer="json")
def create_assignment(request):
    data, error = validated_body(request, AssignmentCreateSchema())
    if error is not None:
        return error
    if CourseService.get_active(request.dbsession, data["course_id"]) is None:
        return json_error(400, {"course_id": ["Mata kuliah tidak ditemukan"]})
    assignment = AssignmentService.create(request.dbsession, data)
    request.response.status = 201
    return AssignmentSchema().dump(assignment)


@view_config(route_name="assignment", request_method="GET", renderer="json")
def get_assignment(request):
    assignment = AssignmentService.get_active(
        request.dbsession, int(request.matchdict["id"])
    )
    if assignment is None:
        return json_error(404, {"id": ["Tugas tidak ditemukan"]})
    return AssignmentSchema().dump(assignment)


@view_config(route_name="assignment", request_method="PUT", renderer="json")
def update_assignment(request):
    assignment = AssignmentService.get_active(
        request.dbsession, int(request.matchdict["id"])
    )
    if assignment is None:
        return json_error(404, {"id": ["Tugas tidak ditemukan"]})
    data, error = validated_body(request, AssignmentUpdateSchema())
    if error is not None:
        return error
    return AssignmentSchema().dump(
        AssignmentService.update(request.dbsession, assignment, data)
    )


@view_config(route_name="assignment", request_method="DELETE")
def delete_assignment(request):
    assignment = AssignmentService.get_active(
        request.dbsession, int(request.matchdict["id"])
    )
    if assignment is None:
        return json_error(404, {"id": ["Tugas tidak ditemukan"]})
    AssignmentService.delete(request.dbsession, assignment)
    return Response(status=204)
