def add(num1, num2):
    try:
        num1 = int(num1)
        num2 = int(num2)
        return num1 + num2
    except Exception as e:
        print('Error occured', e)
        return 0
    finally:
        print('Function has been executed')

result = add(5, 10)
print(result)

result = add(5, 20)
print(result)

print('Hello World')

def div(num1, num2):
    try:
        num1 = int(num1)
        num2 = int(num2)
        return num2 // num1
    except ZeroDivisionError as e:
        print('Number can\'t be divided by zero', e)
        return 0
    except Exception as error:
        print('Error Occurred: ', error)
    finally:
        print('Function has been executed')

result = add(5, 10)
print(result)

result = div(1, 'jkskdjkds')
print(result)

print('Hello World')