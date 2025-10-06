'''
List
Tuple
Set
Dict
'''
# List is mutable, Not unique, Ordered
names = ['Apple', 'Samsung', 'Hp', 'Dell', 1, 5.5, True]
        # 0            1      2      3     4   5     6
# for name in names:
#     print(f'Value: {name} | Datatype: {type(name)}')

# print(len(names))

# for i in range(len(names)):
#     print(f'Index: {i}, Value: {names[i]}')

for i in range(len(names)-1, -1, -1):
    print(f'Index: {i}, Value: {names[i]}')

# -1 it is considered as a last elements
# 

# print([name for name in names]) used for inside the print

# Reverse Order
# print(names[::-1]) # start:stop:step stop/end is Exclusive

# names.pop() #Removes last element from the list
# names.pop()
# names.pop()
# print(names)

# names.append('Lenovo') #adds element at the end
# names.append('Acer')
# names.append('Asus')
# print(names)

# # names.clear() # Clears the list
# # print(names)

# names.insert(0, "Realme")
# # names.insert()
# print(names)

# names.insert(2, "Mi")
# print(names)


# names.insert(3,'anand')
# print(names)

# names.pop()
# print(names)

# names.append('honor')
# names.remove('Hp')
# x = names.count('Dell')
# print(names)
# print(x)