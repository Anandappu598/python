'''
class 
    init (default const)
    properties
    methods
'''

class Student:
    
    def __init__(self):
        rollno = 1
        name = 'Piyush'
        course = 'Python'
        gender = "Male"
        address = "Jayanagar"

        print(f'{rollno} \n{course}')
        print(address)
        print(name)
        print(gender)

student1 = Student()
student2 = Student()
student3 = Student()
student4 = Student()
student5 = Student()
print(student1)
print(student2)
print(student3)

def hello():
    print('Hello')


class Student:
    
    def __init__(self, rollno, name, course, address, gender):
        self.rollno = rollno
        self.name = name
        self.course = course
        self.gender = gender
        self.address = address

    def display_name(self):
        print(self.name)
        print(f'{self.rollno} \n{self.course}')
        print(self.address)
        print(self.gender)

student1 = Student(1, 'Piyush', 'Python', 'Jayanagar', 'Male')
student2 = Student(2, 'Anand', 'Python', 'Jayanagar', 'Male')
student3 = Student(3, 'Shekar', 'Python', 'Jayanagar', 'Male')
student4 = Student(4, 'Rahul', 'Python', 'Jayanagar', 'Male')
print(student1.display_name())
print(student2.display_name())
print(student3.display_name())
print(student4.display_name())

class Student:
    def __init__(self):
        self.rollno = 0
        self.name = 'Unknown'
        self.course = 'Not mentioned'
        self.gender = 'Not mentioned'
        self.address = 'Not mentioned'

    def get_data(self, rollno, name, course, address, gender):
        self.rollno = rollno
        self.name = name
        self.course = course
        self.gender = gender
        self.address = address

    def get_user_data(self):
        self.rollno = int(input('Enter RollNo: '))
        self.course = input('Enter Course: ')
        self.name = input('Enter Name: ')
        self.gender = input('Enter Gender: ')
        self.address = input('Enter Address: ')

    def display_name(self):
        print(self.name)
        print(f'{self.rollno} \n{self.course}')
        print(self.address)
        print(self.gender)

students = [] 

for i in range(2):
    student = Student()
    student.get_user_data()
    students.append(student)

for student in students:
    student.display_name()