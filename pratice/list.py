# thislist = ['anand','apple','mango']
# print(thislist)

# thislist.append('me')
# print(thislist)

# thislist.insert(1,'list')
# print(thislist)

# thatlist = [10,89,'mi']

# # thislist.append(thatlist)
# print(thislist)
# print(thislist[-1])

# to = thislist + thatlist
# print(to)


# print(thislist[1:2])

# thislist.pop(1)
# print(thislist)

# thislist.remove('me')
# print(thislist)

# def add(that,food):
#     ap = int(input('enter the number '))
#     if ap > 0:
#         that.append(ap)
#     else:
#         print('you entered the zero')
#     that.sort()
#     that.insert(1,5987)
#     that.extend(food)
#     me = that
#     print(me)
#     print(len(me))
#     print(me[0])


# num = [10,56,1,75,98]
# fo = [89]
# add(num,fo)



# t = ('anand','mango',)

# print(type(t))

# a = {1, 2, 3, 4, 5}
# b = {4, 5, 6, 7}

# c = a.union(b)
# print(c)

# c = a.intersection(b)
# print(c)
# c = a.difference(b)
# print(c)


# def average_marks(score):
#     avg = sum(score.values()) / len(score)
#     for name,marks in score.items():
#         if marks > avg:
#             print(name)


# scores = {"Anna": 85, "Ben": 70, "Clara": 90, "David": 60}
# # average_marks(scores)

# print(scores.keys())
# print(scores.values())
# print(scores.items())

# scores.update({'anand':87})
# print(sum(scores.values()))
# print(scores)




# def above_average_students(scores):
#     average_score = sum(scores.values()) / len(scores)
#     return [name for name, score in scores.items() if score > average_score]

# # Example usage
# scores = {"Anna": 85, "Ben": 70, "Clara": 90, "David": 60}
# print(above_average_students(scores))  # Output: ['Anna', 'Clara']

'''
Write a function that returns the maximum number from a list.
Input: [3, 7, 2, 9, 5] → Output: 9

Write a function that counts how many odd numbers are in a list.
Input: [1, 2, 3, 4, 5, 6] → Output: 3
'''
# num = [3, 7, 2, 9, 5]
# def max_number(nu):
#     nu.sort()
#     num = nu
#     print(num[-1])

# max_number(num)



# def odd_number(nu):
#      print(sum(1 for num in nu if num % 2 != 0))

# num = [1, 2, 3, 4, 5, 6]
# odd_number(num)

'''Write a function that returns the first element of a tuple.
Input: (10, 20, 30) → Output: 10

Write a function that checks if an element exists in a tuple.
Input: (1, 2, 3, 4), element = 3 → Output: True'''

# tu = (10,20,30,)
# print(tu[0])

# if 30 in tu:
#     print(True)


# ser = {10,20,30,40}
# ser.add(50)
# print(ser)
# print(len(ser))


# thiskey = {"a": 1, "b": 2, "c": 3}
# x = thiskey.get("b")
# print(x)

# thiskey.update({"d":40})
# print(thiskey)



num = [1, 2, 3, 4, 5, 6]
print(num[-1])