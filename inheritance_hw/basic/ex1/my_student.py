from student import Student

student1 = Student("shay","shayc.qa@gmail.com","python",True)
student2 = Student("Noa","noa@gmail.com","python",True)
student3 = Student("Tal","tal@gmail.com","php",False)


student1.student_info()
student2.student_info()
student3.student_info()
print(repr(student1))