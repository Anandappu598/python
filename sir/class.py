# class Student:

#     def __init__(self):
#         roll_no = 1
#         name = 'anand'
#         cousre = 'py'
#         address = 'hessaragatta'
    
    

#         print(roll_no)
#         print(name)
#         print(cousre)
#         print(address)

# stu1 = Student()
# print(stu1)


# class Student:
#     def getdata(self,rollno,name,course,address):
#         self.rollno = rollno
#         self.name = name
#         self.course = course
#         self.address = address

#     def data(self):
#         print(self.rollno)
#         print(self.name)
#         print(self.course)
#         print(self.address)

# st = Student()
# st.getdata(1,'anand','py','hessaragatta')
# st.data()



class Student:

    def getdata(self):
        self.rollno = int(input('enter the rollno '))
        self.name = input('enter the name ')
        self.course = input('enter the course ')
        self.address = input('enter the address ')

    def display_data(self):
        print(self.rollno)
        print(self.name)
        print(self.course)
        print(self.address)

stu = Student()
stu.getdata()
stu.display_data()