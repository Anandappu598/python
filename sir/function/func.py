'''
def fun_name(parameters):      #params -> optional
----exe stmts
---return value (optional)
'''

# def greet_hello():
#     print('Hello, Good Morning :)')

# greet_hello()

# def greet_user(name, num):
    
#     if num == 1:
#         time = 'Morning'
#     elif num == 2:
#         time = 'Afternoon'
#     else:
#         time = 'Evening'
#     print(f'Hello {name}, Good {time} :)')

# name = input('Enter your name: ')
# greet_user(name, 1)
# greet_user(name, 2)
# greet_user(name, 3)

# global 
# local

# num = 5
# print('Num:', num) 

# def print_num():
#     global num
#     num = 10
#     print('Num:', num) 

# # print('Num:', num)

# print_num() 

# print('Num:', num)

# def add(num1, num2): # num = -5 , num2 = 10
#     sum = num1 + num2
#     print(sum)

# add(-5, 10)

# def add(num1, num2):
#     return num1 + num2
#     # return sum

# print(add(5,10))

# def validate_username(name):
#     if len(name) > 2: # name > 2 char
#         return True
#     else:
#         return False

# # signup
# username = input('Enter name: ')
# is_valid = validate_username(username)

# if is_valid == True:
#     print('GO ahead with asking password')
# else:
#     print('Invalid username')

def smallest_and_largest_nos(list_of_numbers):
    list_of_numbers.sort()
    nums_sorted = list_of_numbers
    print(nums_sorted)
    smallest = nums_sorted[0] # First element
    largest = nums_sorted[-1] # Last elemt
    print('smallest and largest is',smallest,largest)

nums = [1, 3, -6, 10, 4, 9, 15, -2]
# result = smallest_and_largest_nos(nums) # Tuple
smallest_and_largest_nos(nums) #Tuple Values
