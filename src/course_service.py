from src.models import CollectiveCourse
from sqlalchemy import select


class CourseService():
    def __init__(self, database):
        self.database = database

    def create_course(self, course_name: str, coach_name: str, nb_attendant_max: int, course_price: int) -> tuple:
        '''Crée un nouveau cours. Vérifie que le nom du cours et du coach a une valeur et que le prix et le nombre
        maximal de participants est positif. Retourne un *tuple* contenat un booléen indiquant la réussite ou l'échec
        et le message correspondant.'''
        if course_name.strip() == "":
            return False, "Le nom du cours ne peut pas être vide."
        
        if coach_name.strip() == "":
            return False, "Le nom du coach ne peut pas être vide."
        
        if nb_attendant_max <= 0:
            return False, "Le nombre maximal de participants doit être positif"
        
        if course_price <= 0:
            return False, "Le prix doit être positif"
        
        with self.database.create_session() as session:
            course = CollectiveCourse (
                name = course_name,
                coach = coach_name,
                price = course_price * 100,
                capacity = nb_attendant_max
            )

            session.add(course)
            session.commit()
        return True, "Cours ajouté avec succès"
    
    def get_all_courses(self) -> list:
        '''Requête de sélection de l'ensemble des cours'''
        with self.database.create_session() as session:
            query = select(CollectiveCourse)
            courses = session.scalars(query).all()

            return courses
    
    def get_full_courses(self) -> list:
        '''Requête de sélection des cours complets'''
        with self.database.create_session() as session:
            query = select(CollectiveCourse).where(CollectiveCourse.registered_count == CollectiveCourse.capacity)
            courses = session.scalars(query).all()

            return courses
        
    def add_new_attendant(self, course_id: int) -> tuple:
        '''Requête d'ajout d'un participant à un cours.'''
        with self.database.create_session() as session:
            query = select(CollectiveCourse).where(CollectiveCourse.id == course_id)
            course = session.scalar(query)

            if course is None:
                return False, "Cours inexistant."
            
            if course.registered_count == course.capacity:
                return False, "Impossible, ce cours est complet"
            
            course.registered_count += 1

            session.commit()

        return True, "Inscription validée."