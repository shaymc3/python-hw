from ex.person import Person


class Teacher(Person):
    def __init__(self,name,email,phone,park_no):
        super().__init__(name,email,phone)
        self.__park_no = park_no

    @property
    def park_no(self):
        return self.__park_no

    @park_no.setter
    def park_no(self, value):
        self.__park_no = value

    @property
    def email(self):
        return f"mail from teacher.py {super().email}"