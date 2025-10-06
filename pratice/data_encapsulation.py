class Employee:
    
    def __init__(self,name,empid,salary):
        self.name = name
        self.empid = empid
        self.__salary = salary

    def details_of_employee(self):
        print(self.name)
        print(self.empid)
        print(self.__salary)

empl = Employee('jayanth',101,35000)
print(empl.empid)
empl.details_of_employee()
