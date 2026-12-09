from marshmallow import ValidationError
from pyramid.response import Response


def json_error(status, errors):
    return Response(json_body={"errors": errors}, status=status)


def validated_body(request, schema):
    try:
        payload = request.json_body
    except (ValueError, UnicodeDecodeError):
        return None, json_error(400, {"body": ["JSON tidak valid"]})
    if not isinstance(payload, dict):
        return None, json_error(400, {"body": ["Objek JSON diperlukan"]})
    try:
        return schema.load(payload), None
    except ValidationError as exc:
        return None, json_error(400, exc.messages)
