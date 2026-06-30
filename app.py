from src.database import Database
from src.course_app import CourseApp
from src.course_service import CourseService

def main():
    database = Database()
    database.create_tables()

    service = CourseService(database)

    course_app = CourseApp(service)
    course_app.start_app()

if __name__ == "__main__":
    main()