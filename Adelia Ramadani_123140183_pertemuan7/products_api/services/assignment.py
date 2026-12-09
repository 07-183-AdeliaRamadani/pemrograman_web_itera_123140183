from ..models.assignment import Assignment
from ..models.course import Course


class AssignmentService:
    @staticmethod
    def list_active(dbsession):
        return (
            dbsession.query(Assignment)
            .join(Course)
            .filter(Assignment.is_active.is_(True), Course.is_active.is_(True))
            .order_by(Assignment.id)
            .all()
        )

    @staticmethod
    def get_active(dbsession, assignment_id):
        return (
            dbsession.query(Assignment)
            .join(Course)
            .filter(
                Assignment.id == assignment_id,
                Assignment.is_active.is_(True),
                Course.is_active.is_(True),
            )
            .first()
        )

    @staticmethod
    def create(dbsession, data):
        assignment = Assignment(**data)
        dbsession.add(assignment)
        dbsession.flush()
        return assignment

    @staticmethod
    def update(dbsession, assignment, data):
        for key, value in data.items():
            setattr(assignment, key, value)
        dbsession.flush()
        return assignment

    @staticmethod
    def delete(dbsession, assignment):
        assignment.is_active = False
        dbsession.flush()
