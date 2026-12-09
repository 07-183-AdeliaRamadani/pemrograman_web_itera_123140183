from marshmallow import Schema, fields, validate


class AssignmentSchema(Schema):
    id = fields.Integer(dump_only=True)
    course_id = fields.Integer(required=True, validate=validate.Range(min=1))
    title = fields.String(required=True, validate=validate.Length(min=2, max=150))
    due_date = fields.Date(allow_none=True)
    is_done = fields.Boolean()
    is_active = fields.Boolean(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class AssignmentCreateSchema(AssignmentSchema):
    pass


class AssignmentUpdateSchema(Schema):
    title = fields.String(validate=validate.Length(min=2, max=150))
    due_date = fields.Date(allow_none=True)
    is_done = fields.Boolean()
