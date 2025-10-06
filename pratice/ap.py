# import random
# '''laptop_password = 'victus'

# for i in range(3):
#     password = input('Enter password: ')

#     if password == laptop_password:
#         print('Login Successful')
#         break
#     else:
#         print('Incorrect Password. Try Again')
# print('your device is locked')'''



# # for i in range(12):
# #     random_num = random.randint(1, 5) #end -> inclusive
# #     print(f'Dice:{i+1}', random_num)

# nae = [10,20,'anand','shekar','jayanth']
# print(f'{nae}')
# print(len(nae))

# for i in range(len(nae)):
#     print(f'index = {i} | value = {nae[i]}')


# for i in range(len(nae)-1,-1,-1):
#     print(f'index = {i} | value = {nae[i]}')

# print([name for name in nae])


age = int(input('enter your age'))
eligibile = 0
if age >= 18:
    print('your are eligible to vote')
else:
    eligibile = 18 - age
    print(f'your are eligible after the {eligibile}')