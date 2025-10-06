'''n = int(input('enter the number'))
for i in range(1):
    sum = n * (n + 1) / 2
    print(int(sum))'''


#2
''''
for i in range(0,50,2):
    print (i)
    if i == 30:
        break'''


#3
'''my_list = [10,-55,45,-34]
for i in  my_list:
    if i < 0:
        first = i
        print(first)
        break '''


#star pattern
'''
n = int(input('enter a number'))
for line_no in range(0,n):
    for star in range(line_no+1):
        print('*', end='')
    print('\n')
        '''

# 4. hollow pattern
'''
n = int(input('enter a number'))
for i in range (n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print ("*" , end=" ")
        else:
            print (" ", end = " ")
    print()'''


# 5. right Aligned pattern

'''n = int(input('enter a number'))
for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")
    for k in range(i):
        print("*", end="")
    print()  
'''

# 6 Inverted Pyramid

'''n = int(input('enter a number'))
for i in range(n):
    for j in range(i):
        print(" ", end="")
    for k in range(n - i):
        print("*", end="")
    print()'''


#7 Diamond Pattern

n = int(input("Enter an odd number for the diamond's height: "))
for i in range(1, n + 1, 2):
    spaces = (n - i) // 2
    print(" " * spaces + "*" * i)

for i in range(n - 2, 0, -2):
    spaces = (n - i) // 2
    print(" " * spaces + "*" * i)


#8  X Pattern

n = int(input("Enter the number of rows: "))

for i in range(n):
    for j in range(n):
        if j == i or j == n - i - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()  



#9  Hollow Pyramid


#10 factorical number

n = int(input("Enter a number: "))
factorial = 1

for i in range(1, n + 1):
    factorial *= i

print("Factorial of", n, "is", factorial)