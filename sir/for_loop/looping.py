# Looping
# For loop
# While 

# For loop
'''
Syntax:

for var in range():
    exe stmts

'''

# While Loop
'''
while cond:
   exe stmts
'''

# For loop to check password
# laptop_password = 'victus'

# for i in range(3):
#     password = input('Enter password: ')

#     if password == laptop_password:
#         print('Login Successful')
#         break
#     else:
#         print('Incorrect Password. Try Again')

# Even numbers
# / -> quo
# % -> rem   
# for num in range(11): 
#     if num % 2 == 0:
#         print('Even: ', num)
#     else:
#         print('Odd: ', num)

# for num in range(1, 11, 2): #start, stop, step 
#     # start -> 1
#     # stop (n-1) -> 11-1 -> 10
#     # step -> 2
#     print('Odd: ', num)

# for num in range(20, 0, -2):
#     print(num)

# table_num = int(input('Enter a no: '))
# for num in range(1, 11): # inclusive : Exact , Exclusive : N-1
#     print(f'{table_num} x {num} = {num * table_num}')

# Nested For Loop
# n_tables = int(input('Enter no till where u want to print tables: '))

# for table_num in range(1, n_tables+1):

#     for num in range(1, 4):

#         print(f'{table_num} x {num} = {table_num * num}')

'''
*
**
***
****
***** no of lines = 5. no of line = no of stars
'''
for line_no in range(0, 6,1):
    for star in range(line_no):
        print('*', end='')
    print('\n')
        