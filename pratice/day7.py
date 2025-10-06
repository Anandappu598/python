# def me():
#     num = 567
#     print(num)

# me()

# def timing(name,time):
#     if time == 10:
#         v = 'good morning'
#     elif time == 1:
#         v = 'good afternoon'
#     elif time == 4:
#         v = 'good evening'
#     else:
#         v = 'good night'
#     print(f'hello {name} {v} how are you')
#     return time

# name = input('enter you name ')
# timing(name,10)



# def add(num1, num2): # num = -5 , num2 = 10
#     sum = num1 + num2
#     print(sum)
#     return sum

# print(add(1,4))



# def validate_username(name):
#     if len(name) > 2:
#         return True
#     else:
#         return False

# name = input('enter the name')
# valid = validate_username(name)
# if valid == True:
#     print('success')
# else:
#     print('failed')



#1



# def even_numbers(list_of_numbers):
#     total = 0
#     print(list_of_numbers)
#     for number in list_of_numbers:
#         if number % 2 == 0:
#             total += number
#     return total



# # def sum_even(numbers):
# #     return sum(n for n in numbers if n % 2 == 0)

# n = int(input('enter the list of numbers '))
# nums = [ ]
# for i in range(n):
#     num = int(input(f'enter the number in list {i+1} '))
#     nums.append(num)
# print(even_numbers(nums))





# words = input('enter the words')
# sp = words.split()
# unique_words = len(set(words))

# print(unique_words)

# def student_marks(marks):
#     sorted_values = dict(sorted(marks.items()))
#     last_key = list(sorted_values.keys())[-1]
#     highest_marks = sorted_values[last_key]
#     print(f'{last_key} higest marks {highest_marks} ')



# students = {
#     'shekar ': 89,
#     'jayanth' : 78,
#     'deva' : 56,
#     'manju': 72
# }

# student_marks(students)
def sort_by_age(age):
    sorted_age = sorted(age)
    print(sorted_age)


person = (23,'anand'),(24,'shekar'),(83,'jayanth')
sort_by_age(person)




