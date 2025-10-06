# args
def add(*args):
    return sum(args)

result = add([1, 5, 10, 24, 55])
print(result)

def names(*args):
    return print(args)

names('Rahul', 'Piyush', 'Shekar', 'Anand')


# kwargs
def display_details(**kwargs):
    print([keys for keys in kwargs.items()])

# display_details(name='Victus', type='Laptop')
display_details(name='Victus', type='Laptop', processor='Ryzen 7')
