# public, protected, private


class Person:

    def __init__(self, first_name='Unknown', age=1, gender='Unknown', phone='7897897891'):
        self.first_name = first_name
        self._age = age
        self.__gender = gender

        self.__phone_num = phone

    def print_details(self):
        print(f'Name: {self.first_name}, Age: {self._age}')
        print(f'Gender: {self.__gender}')
        self.__print_phone_number()

    def __print_phone_number(self):
        print('Phone Number', self.__phone_num)