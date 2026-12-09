from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from ..models import get_database_url
from ..models.assignment import Assignment
from ..models.course import Course


def main():
    engine = create_engine(get_database_url())
    with Session(engine) as session, session.begin():
        examples = (
            ("IF2110", "Pemrograman Web", 3, "Membuat REST API Pyramid"),
            ("IF2120", "Basis Data", 3, "Membuat diagram relasi"),
        )
        for code, name, semester, title in examples:
            course = session.scalar(select(Course).where(Course.code == code))
            if course is None:
                course = Course(code=code, name=name, semester=semester)
                session.add(course)
                session.flush()
                print(f"Menambahkan mata kuliah {code} - {name}")
            assignment = session.scalar(
                select(Assignment).where(
                    Assignment.course_id == course.id, Assignment.title == title
                )
            )
            if assignment is None:
                session.add(Assignment(course_id=course.id, title=title))
                print(f"Menambahkan tugas: {title}")
    engine.dispose()


if __name__ == "__main__":
    main()
