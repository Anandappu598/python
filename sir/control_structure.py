# Various Control Struct:
# if , if-else, if-elif - Control Struct
# for, while - Looping

'''
if cond:
----statements
----statements          4 spaces = 1 tab -> Indentation
'''

num1 = int(input('Enter a no: '))
if num1 > 100:
    if num1 > 500:
        print('number is greater than 500')
    else:
        print('number is greater than 100 and less then or equal to 500')
elif num1 > 5:
    print ('number is greater then 5 and less then 100')
else:
    print('number is less then or equal to 5')


# Authentication
database_username = 'victus'
database_password = 'Laptop@123'
# ps1, ps2, ps3, ps1,,,,
# victus, ....., hp
username = input('Enter username: ')

if username == database_username:
    
    password = input('Enter password: ')

    if password == database_password and username == database_username:
        print('Login Successful.')
    else:
        print('Incorrect Password')
else:
    print('Incorrect username')

'''
and -> all cond are true 
or -> True if atleast one cond is true
not -> False -> True, True -> False (Reverse)
'''