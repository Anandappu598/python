def add(*d):
    return sum(d)

print(add(12,34,5,6))


def ba(**kwargs):
    print(kwargs)

ba(name = 'anand')