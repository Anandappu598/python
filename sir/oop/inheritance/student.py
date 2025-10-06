from person import Person

class Student(Person):
    
    def get_marks(self, sub1, sub2, sub3):
        self.sub1 = sub1
        self.sub2 = sub2
        self.sub3 = sub3

    def calculate_marks(self):
        add = self.sub1 + self.sub2 + self.sub3
        print('Total Marks: ', add)

    def print_marks(self):
        print('Sub 1 (Math): ', self.sub1)
        print('Sub 2 (Sci): ', self.sub2)
        print('Sub 3 (soc): ', self.sub3)

    def print_details(self):
        return super().print_details()


student = Student()
student.get_marks(sub3=24, sub2=25, sub1=26)
student.print_marks()
student.calculate_marks()
student.print_details()
