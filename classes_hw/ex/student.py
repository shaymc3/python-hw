from ex.person import Person

class Student(Person):

    def __init__(self,name,email,phone,avg_grade):
        super().__init__(name,email,phone)
        self.__avg_grade = avg_grade

    @property
    def avg_grade(self):
        return self.__avg_grade

    @avg_grade.setter
    def avg_grade(self, value):
        self.__avg_grade = value    