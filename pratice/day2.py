'''#1
a = 222
b = 7.98
c = 'anand'
print(type(a),a)
print(type(b),b)
print(type(c),c)

#2
num1 = int(input('Enter 1st number'))
num2 = int(input('Enter 2nd number'))
add = num1 + num2
sub = num1 - num2
mul = num1 * num2
print('addition of two numbers is',add)
print('subtraction of two numbers is',sub)
print('multiplication of two numbers is',mul)

#3
price = float(input('enter a floating number'))
quantity = int(input('enter a number'))
total_cost = price + quantity
print(total_cost)

#4
x = int(input('enter a number'))
a = float(x)
print(x)
print(a)

#5
a = int(input('enter a number'))
if a > 0:
    print(f'{a} is a positive number')
elif a < 0:
    print(f'{a} is a negative number')
else:
    print(f'{a} is 0')

#6
num1 = int(input('enter a number'))
num2 = int(input('enter num2'))

if num1 > num2:
    print('num1 is greater than num2')
else:
    print('num2 is greater')

#7

pr1 = int(input('enter age'))
if pr1 >= 18:
    print('eligible to vote')
else:
    print('not eligible to vote')




a = int(input('enter a number'))
b = int(input('enter b number'))
c=  int(input('enter c number'))
if a > b:
    if a > c:
        print('a is greater than b and c')
    else:
        print('a is greater then b but less than c')
elif b > c:
    print ('b is greater than c')
else:
    print ('c is greater')'''
# #9
# a = int(input('enter a number'))
# if (a % 3 == 0):
#     if(a % 5 == 0):
#         print('a is divisble by 3 and 5')
#     else:
#         print('a is divisile only 3')
# if a % 5 == 0:
#     print('a is divisible by 5')
# else:
#     print(' a is not divisible ethier 3 and 5')

'''

#10
a = input('enter a string')

if len(a) < 5:
    print('string length is short')
elif len(a) >= 5 and len(a) < 10:
    print('string length is medium')
else:
    print('string length is long')
'''


# hours = float(input('enter the hours '))
# if hours <= 2:
#    print ('parking charge is 20')
# elif hours > 2 and hours < 5:
#    hours -= 2
#    hours *= 10
#    print (f' parking charge is {hours + 20}')
# else:
#    print ('parking charge is 50')



# n = int(input('enter the no of peoples'))
# ticket = 150
# total_cost = 0
# for i in range(n):
#    ages = int(input(f'enter you age {i+1}'))
#    if ages <= 10:
#       cost_10 = 50/100*ticket
#    elif ages >= 60:
#       cost_60 = 30/100*ticket
#    else:
#       cost = 150
#       total_cost = cost + cost_10 + cost_60
# print(total_cost)




n = int(input('Enter the number of people: '))
ticket_price = 150
total_cost = 0

for i in range(n):
    age = int(input(f'Enter age of person {i+1}: '))
    
    if age < 10:
        total_cost += ticket_price * 0.5  # 50% discount
    elif age >= 60:
        total_cost += ticket_price * 0.7  # 30% discount
    else:
        total_cost += ticket_price        # No discount

print(f'Total cost for {n} people is ₹{total_cost}')



