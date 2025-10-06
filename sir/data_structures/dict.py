#Dict; Unordered, Mutable, Unique Key
dictionary = {
    1: 2,
    'name': 'Value'
}

print(dictionary)

dictionary.update({'Device': 'Laptop'})
print(dictionary)

dictionary.update({'Device': 'Smartphone'})
print(dictionary)

dictionary.update({1: 5})
print(dictionary)

dictionary.pop('Device')
print(dictionary)



print(dictionary.values())

print(dictionary.keys())

for item in dictionary.values():
    print(item)