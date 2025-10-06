# class Book:
#     def __init__(self ,color, pages,):
#         self.color=color
#         self.__pages=pages

#     def print(self):
#         print(self.color)
#         print(self.__pages)

# obj = Book('blue',100)
# print(obj.__pages)
# obj.print()

        
class Animal:
    def __init__(self,animal_name):
        self.animal_name=animal_name
    def make_sound(self):
        print(f'{self.animal_name}can make sound')
    def hunt(self):
        print(f'{self.animal_name} can attack')
    def climb(self):
        print(f'{self.animal_name} can climb')

class Dog(Animal):
    def make_sound(self):
        print(f'{self.animal_name}Barks')

class Leopard(Animal):
    def makee_sound(self):
        print(f'{self.animal_name}Meow')
          

dog = Dog('tiger') 
dog.climb()
dog.hunt()
dog.make_sound()    
leopard= Leopard('Leopard')
leopard.climb()
leopard.make_sound()