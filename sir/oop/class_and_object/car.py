class Car:

    def __init__(self):
        self.brand = 'Generic'
        self.model = 'Generic'
        self.color = 'White'
    
    def get_car_data(self):
        self.brand = input('Enter Brand')

    def move_forward(self):
        print('Moving Forward')
    
    def change_gear(self):
        print('Changing Gear')

    def apply_break(self):
        print('Applying Break...')
        print('Stopped')

    def window(self, option):
        if option == 1:
            print('Fully Open')
        elif option == 2:
            print('Half Open')
        else:
            print('Closed')

car1 = Car()
car1.change_gear()