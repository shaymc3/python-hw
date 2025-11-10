from ex.person import Person
from ex.student import Student
from ex.techer import Teacher

shay = Student("shay","Shay@gmail.com",12345,500)
shay2 = Person("shay","Shay@gmail.com",12345)
shay3 = Teacher("shay","Shay@gmail.com",12345,"5166")
print(shay.avg_grade)
print(shay2.email)
print(shay3.email)
shay.print_name()