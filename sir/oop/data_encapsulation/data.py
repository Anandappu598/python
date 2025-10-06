from person import Person

class Student(Person):

    def __init__(self, first_name='Unknown', age=1, gender='Unknown', phone='7897897891'):
        super().__init__(first_name, age, gender, phone)
        self.print_details()
        print(self.first_name)



student = Student()
print(student._age)
student.print_details()

person1 = Person()
# person1.__print_phone_number()