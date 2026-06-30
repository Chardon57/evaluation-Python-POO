class CourseApp():
    def __init__(self, service) -> None:
        self.tools = service
        self.running = True

    def start_app(self) -> str:
        '''Gestion du démarrage de l'application, demande à l'utilsateur son choix et le passe aux
        méthodes gérant les actions.'''
        while self.running:
            self.display_menu()
            choice = input("Votre choix : ")
            return choice
    
    def display_menu(self) -> None:
        '''Affichage du menu'''
        print()
        print("=== Studio Booking Manager ===\n")
        print("1 - Créer un cours")
        print("2 - Afficher les cours")
        print("3 - Inscire une personne à un cours")
        print("4 - Afficher les cours complets")
        print("5 - Quitter\n")

    def handle_choice(self, choice: str) ->None:
        '''Gestion du choix de l'utilisateur avec détection des choix ne faisant pas partie
        des options disponibles'''
        match choice:
            case "1":
                self.add_couse_menu()
            case "2":
                self.display_all_courses()
            case "3":
                self.register_attendant()
            case "4":
                self.display_full_courses()
            case "5":
                self.running = False
            case _:
                print("Choix invalide")

    def add_couse_menu(self) -> None:
        '''Interroge l'utilisateur et crée un nouveau cours. Si une erreur est détectée, un message
        d'erreur correspondant s'affiche.'''
        course_name = input("Nom du cours : ")
        coach_name = input("Coach : ")
        nb_attendant_max = input("Capacité : ")
        price = input("Prix d'une partie : ")

        try:
            price = float(price)
        except ValueError:
            print("Prix invalide")
            return

        success, message = self.service.create_course(course_name, coach_name, nb_attendant_max, price)
        if not success:
            print(f"Erreur : {message}")
        print(message)

    def _display_courses(self, courses: list, error_message: str) -> None:
        '''Méthode utilitaire pour afficher une liste de cours issue d'une requête en
        base de données.'''
        if len(courses) == 0:
            print(error_message)
            return
        for course in courses:
            print(f"#{course.id} - {course.name}")
            print(f"Coach : {course.coach}")
            print(f"Places : {course.registered_count} / {course.capacity}")
            print(f"Places restantes : {course.capacity - course.registered_count}")
            print(f"Prix du cours : {course.price / 100}")
            print(f"CA potentiel : {course.price * course.capacity}")
            print(f"CA actuel : {course.price * course.registered_count}\n")

    def display_all_courses(self) -> None:
        '''Affiche l'ensemble des cours. Affiche un message si aucun cours n'est trouvé.'''
        courses = self.service.get_all_courses()
        self._display_courses(courses,"Aucun cours enregistré.")

    def display_full_courses(self) -> None:
        '''Affiche la liste des cours comlets. Affiche un messge d'information sir aucun
        cours n'est complet.'''
        courses = self.service.get_full_courses()
        self._display_courses(courses, "Aucun cours complet.")

    def register_attendant(self) -> None:
        '''Ajoute un nouvel inscrit.'''
        course_id = input("Identifiant du cours : ")
        if not course_id.isdigit():
            print("Valeur invalide")

        course_id = int(course_id)

        if course_id <= 0:
            print("Erreur : l'identifiant doit être prositif.")

        success, message = self.service.add_new_attendant(course_id)

        if not success:
            print(f"Erreur : {message}")
            return
        print(message)