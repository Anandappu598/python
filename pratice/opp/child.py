from inheritence import Person

class Student(Person):


    def stumarks(self ,marks):
        self.marks = marks
    
    def print_marks(self):
        print(self.marks)

stu = Student()
stu.name('anand',23,'male')
stu.stumarks(45)
stu.printn()
stu.print_marks()