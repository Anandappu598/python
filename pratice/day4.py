import random
'''
while True:

    num = random.randint(1, 5)
    guess = int(input('enter the number to guess'))
    print (num)
    if num == guess:
        print ('youe guess is correct ')
        break
    else:
        print ('try again')'''
'''
num = int(input('enter the number'))
sum = 0
in_num = num
while num > 0:
    rem = num % 10

    sum = sum + rem

    num = num // 10
print (f'sum of {in_num} is :',sum)'''


#1
''' 
num = 1
while num < 11:
    print(num)
    num += 1'''


#2
''' 2
i = 0
while (i < 21):
    if i % 2 == 0:
        print (i)
    i += 1
'''
#3 
# n = int(input('enter a number '))
# while True:
#     sum = n * (n +1 )/ 2
#     print (sum)
#     break

#4

'''n = int(input("Enter a number: "))
fact = 1
while n > 0:
    fact *= n
    n -= 1
print("Factorial:", fact)'''

''' 5
num = 10
while num > 0:
    print (num)
    num -= 1
'''

'''#6
n = int(input('enter a number'))
count = 0
while n != 0:
    n = n // 10
    count += 1
    print (count)
    '''

#7
'''n = int(input('enter a number'))
re = 0
while n != 0:
    di = n % 10
    re = re * 10 + di
    n = n // 10
print(re)'''

#8
n = int(input('enter the number'))
ori = n
pa = 0
while n != 0:
    di = n % 10
    pa = pa * 10 + di
    n = n // 10

if ori == pa:
    print(f'{ori} is a palindrome')
else:
    print(f'{ori} is not a palindrome')


# #9
# n = int(input('enter the number '))
# mul = 1
# while mul < 10:
#     print(f'{n} x {mul} = {n * mul}')
#     mul += 1


# #10

# #11
# n = 0
# while True :
#     n = int(input (' enter a number'))
#     if n == 0:
#         break
#     print (n)


# while True:

#     num = random.randint(1, 100)
#     guess = int(input('enter the number to guess'))
#     print (num)
#     if num == guess:
#         print ('youe guess is correct ')
#         break
#     else:
#         print ('try again')