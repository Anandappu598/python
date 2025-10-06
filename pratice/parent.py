# class Spaceship:

#     def __init__(self,name,shield_level):
#         self.name = name
#         self.shield_level = shield_level

#     def status(self):
#         print('spaceship name',self.name)
#         print('sheildlevel is',self.shield_level)

# sp1 = Spaceship('dargon',1000)
# sp1.status()
# sp2 = Spaceship('dino',999)
# sp2.status()



class Warrior:

    def __init__(self):
        self.strong = 30
        self.medium = 20
        self.low = 10

    def warrior_name(self,w_name1,w_health1):
        self.w_name1 = w_name1
        self.w_health1 = w_health1

    def damage_attack(self,attacktype):
        print(f'{self.w_name1} attacks')
        if attacktype == 'strong':
            damage = self.strong
        elif attacktype == 'medium':
            damage = self.medium
        elif attacktype == 'low':
            damage = self.low
        else:
            print('invalid attack type')
            
        if self.w_health1 <= 0:
            print(f'{self.w_name1} is already dead')
        else:
            self.w_health1 -= damage
            if self.w_health1 == 0 :
                print('took the damage and died',self.w_health1)
            else:
                print('he took the damage and remaining health is ',self.w_health1)

war = Warrior()
war.warrior_name('thor',100)

attackinput = input('enter the type of attack')
war.damage_attack(attackinput)





# class Character:

#     def __init__(self,name,level):
#         self.name = name
#         self.level = level

#     def info(self):
#         print(f'Character {self.name}  | level is {self.level}')



# class Enemy:
#     def attack(self):
#         print("Enemy attacks with claws!")



# class TreasureChest :

#     def __init__(self,gold,gems):
#         self.gold = gold
#         self.gems = gems

#     def total_value(self):
#         add = self.gems + self.gold
#         print('total value ',add)
        