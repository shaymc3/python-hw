from person import Person


class Student(Person):

    def __init__(self,name,email,course_name,active:bool):
        super().__init__(name,email)
        self.__course_name = course_name
        self.__active = active

    def student_info(self):
        self.print_info()
        print(f"course name: {self.__course_name}, active: {self.__active}\n")

