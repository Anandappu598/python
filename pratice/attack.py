from parent import TreasureChest

# class Mage(Character):

#     def cast_spell(self):
#         spell_name = "Mage Gandalf casts Fireball using 50 mana!"
#         print(spell_name)


# ma = Mage('Gandalf',10,)
# ma.info()
# ma.cast_spell()

# class Dragon(Enemy):

#     def attack(self):
#         super().attack()
#         an = 'Dragon breathes fire!'
#         print(an)

# d = Dragon()
# d.attack()



class Magicchest(TreasureChest):

    def __init__(self, gold, gems,manacrystals):
        super().__init__(gold, gems)
        self.manacrystals = manacrystals

    def openChest(self):
        super().total_value()
        add = self.gold + self.gems + self.manacrystals
        print(f'gold {self.gold} | gems {self.gems} | manacrystal {self.manacrystals}')
        print('total value',add)

ma = Magicchest(10,20,30)
ma.openChest()