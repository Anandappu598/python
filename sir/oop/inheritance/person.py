class Person:

    def __init__(self):
        first_name = input('enter the name')
        age = int(input('enter '))
        gender = input('enter the gender')
        self.first_name = first_name
        self.age = age
        self.gender = gender

    def print_details(self):
        print(f'Name: {self.first_name}, Age: {self.age}')
        print(f'Gender: {self.gender}')