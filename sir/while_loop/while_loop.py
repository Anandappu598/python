import random # random -> random numbers

#exclusive -> n -1
# inclusive -> n
# for i in range(12):
#     random_num = random.randint(-5, 5) #end -> inclusive
#     print('Dice:', random_num)

'''
syntax:

while cond:
   exe statmt
'''



while True:
     user_input = int(input('Guess the no: '))
     random_num = random.randint(1, 5)
     print(f'Random Number Generated: {random_num}')

     if random_num == user_input:
         print('Your guess is correct.')
         break
     else:
         if user_input > 25:
            print ('input is high')
         else:
            print('input is less')


# Number: 2356
# Take the input as number 2356.
# Then add each digit from that number
# print the sum
'''num = 2356 #expected output: 16
sum = 0
initial_num = num
# % -> Rem
# / -> Quotient. Float. // -> Quotient of type int
while num > 0:
    rem = num % 10 # rem
    
    sum = sum + rem

    num = num // 10

print(f'Sum of {initial_num} individual digits: {sum}' ) '''


'''
 Trick
 Get last digit  -> n % 10 gives last digit. 
 Remove last digit -> n // 10 removes last digit.
'''