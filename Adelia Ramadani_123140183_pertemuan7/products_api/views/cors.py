from pyramid.view import view_config
from pyramid.response import Response


@view_config(route_name="cors", request_method="OPTIONS")
def preflight(request):
    return Response(status=204)
