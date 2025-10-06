class Animal:
    
    def __init__(self, animal_name):
        self.animal_name = animal_name

    def make_sound(self):
        print(f'{self.animal_name} can make sound')

    def hunt(self):
        print(f'{self.animal_name} can attack')

    def climb(self):
        print(f'{self.animal_name} can climb')

class Dog(Animal):

    # FUNCTION OVERRIDING    
    def make_sound(self):
        super().make_sound()
        print(f'{self.animal_name} Barks')
    
class Leopard(Animal):

    # FUNCTION OVERRIDING
    def make_sound(self):
        print(f'{self.animal_name} Meow')

dog = Dog('Dog')
dog.climb()
dog.hunt()
dog.make_sound()

leopard = Leopard('Leopard')
leopard.make_sound()