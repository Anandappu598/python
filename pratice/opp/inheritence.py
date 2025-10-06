class Person:

    def name(self,first,age,gen):
        self.firstname = first
        self.age = age
        self.gender = gen

    def printn(self):
        print(self.firstname)
        print(self.age)
        print(self.gender)

# per = Person()  # per is object name amd Person() is a class name
# per.name('anand',23,'male') # method calling
# per.printn()
# print(per)