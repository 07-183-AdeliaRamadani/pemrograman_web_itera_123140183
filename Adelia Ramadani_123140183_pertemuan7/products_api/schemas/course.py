from marshmallow import Schema, fields, validate


class CourseSchema(Schema):
    id = fields.Integer(dump_only=True)
    code = fields.String(required=True, validate=validate.Length(min=3, max=20))
    name = fields.String(required=True, validate=validate.Length(min=2, max=100))
    semester = fields.Integer(required=True, validate=validate.Range(min=1))
    is_active = fields.Boolean(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class CourseCreateSchema(CourseSchema):
    pass


class CourseUpdateSchema(Schema):
    name = fields.String(validate=validate.Length(min=2, max=100))
    semester = fields.Integer(validate=validate.Range(min=1))
