from animal import Animal

class Dog(Animal):
    
    def make_sound(self,dogg):
        print('Boww Boww',dogg)

doggy = Dog()
doggy.make_sound('hi')
doggy.move()