from ..models.course import Course


class CourseService:
    @staticmethod
    def list_active(dbsession):
        return dbsession.query(Course).filter_by(is_active=True).order_by(Course.id).all()

    @staticmethod
    def get_active(dbsession, course_id):
        course = dbsession.get(Course, course_id)
        return course if course and course.is_active else None

    @staticmethod
    def get_by_code(dbsession, code):
        return dbsession.query(Course).filter_by(code=code).first()

    @staticmethod
    def create(dbsession, data):
        course = Course(**data)
        dbsession.add(course)
        dbsession.flush()
        return course

    @staticmethod
    def update(dbsession, course, data):
        for key, value in data.items():
            setattr(course, key, value)
        dbsession.flush()
        return course

    @staticmethod
    def has_active_assignments(dbsession, course_id):
        from ..models.assignment import Assignment

        return (
            dbsession.query(Assignment.id)
            .filter_by(course_id=course_id, is_active=True)
            .first()
            is not None
        )

    @staticmethod
    def delete(dbsession, course):
        course.is_active = False
        dbsession.flush()
