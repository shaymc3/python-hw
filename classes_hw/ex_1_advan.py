class Student:

    def __init__(self, name, email, city, address,age,grades):

        self.__grades = list(grades)
        self.__age = age
        self.__address = address
        self.__city = city
        self.__email = email
        self.__name = name

    def average(self):
        average = 0
        for grade in self.__grades:
            average += grade
        return average / len(self.__grades)

    def __str__(self):
        return (f'\nStudent name: {self.__name}, Age: {self.__age}, Email: {self.__email}\n' 
                f"City: {self.__city}, Address: {self.__address}, Grades: {self.__grades}\n")


shay = Student('Shay','shayc.qa@gmail.com','Ashdod','Mhapilim',35,(100,90,85,100,95))
yoni = Student('Yoni', 'yoni.k@gmail.com', 'Haifa', 'HaMasger', 32, (95, 87, 90, 93, 88))
moran = Student('Moran', 'moran99@gmail.com', 'Beer Sheva', 'Ben Gurion', 27, (78, 85, 82, 80, 84))
eli = Student('Eli', 'eli.q@gmail.com', 'Rishon Lezion', 'Hagana', 30, (90, 91, 89, 92, 88))
noa = Student('Noa', 'noa.l@gmail.com', 'Petah Tikva', 'Yavne', 26, (85, 87, 90, 86, 88))

student_list = [shay,yoni,moran,eli,noa]
total_average = 0

for student in student_list:
    print(f'{student}Average: {student.average()}')
    total_average += student.average()

print("\nTotal average: ",total_average/ len(student_list))
