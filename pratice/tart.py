'''num1 = 23
num2 = 44
add = num1 + num2
print(add)
a = int(input('enter a number'))
b = int(input('enter b number'))
c= a * b
print(f'{a} multiplies {b} is equals to',c)
if c > 100:
    if c > 500:
        print('number is greater than 500')
    else:
        print('number is greater then 100 and less them or equal to 500')
elif c > 5:
    print ('number is less then 100 and greater than 5 ')
else:
    print (' number is less than 5 or equal to 5')


n = int(input('enter a number'))

for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print("*" , end="")
        else:
            print(" " , end="")
    print()




n = int(input('enter a number'))
for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print ("*" , end=" ")
        else:
            print (" ", end = " ")
    print()
    '''


'''n = int(input("Enter an odd number for the diamond's height: "))

# Top half
for i in range(1, n + 1, 2):
    spaces = (n - i) // 2
    print(" " * spaces + "*" * i)

# Bottom half
for i in range(n - 2, 0, -2):
    spaces = (n - i) // 2
    print(" " * spaces + "*" * i)'''


# n = int(input('Enter the number: '))
# original = n
# rev = 0

# while n != 0:
#     digit = n % 10
#     rev = rev * 10 + digit
#     n = n // 10

# if original == rev:
#     print("It's a palindrome")
# else:
#     print("It's not a palindrome")




# n = int(input("Enter a number: "))
# fact = 1
# while n > 0:
#     fact *= n
#     n -= 1
# print("Factorial:", fact)


# n = int(input('enter the no of peoples'))
# ticket = 150
# total = 0
# total_cost = 0
# tota_cost = 0
# tot_cost = 0
# for i in range(n):
#     age = int(input(f'enter yout age {i+1}'))
#     if age <= 10:
#         tota_cost = 50/100*ticket
#     elif age >= 60:
#         tot_cost = 30/100*ticket
        
#     else:
#         total = ticket
# total_cost = total + tota_cost + tot_cost

# print(total_cost)




# n = int(input('enter the no of tables'))
# for i in range(1,n+1):
#     for tables in range (1,11):

#         print(f'{i} x {tables} = {i * tables}')



# n_tables = int(input('Enter no till where u want to print tables: '))

# for table_num in range(1, n_tables+1):

#     for num in range(1, 11):

#         print(f'{table_num} x {num} = {table_num * num}')



# n = int(input('enter the no '))
# for i in range(0,n,2):
#     print (i)


# n = int(input('enter the no'))
# di = 0
# while(n != 0):
#     rem = n % 10
#     di = di * 10 + rem
#     n = n // 10
# print(di)

n = int(input('enter the no'))
count = 0
while(n > 0):
    n = n // 10
    count += 1
print(count)
    
n = int(input('Enter the number of people: '))
total_cost = 0

for i in range(n):
    age = int(input(f'Enter age of person {i+1}: '))