def logger(func):

    def init():
        print('Starting the execution')
    
    

    def wrapper(*args, **kwargs):
        init()
        result = func(*args, **kwargs)
        print('Ending the execution')
        return result
    
    return wrapper


# @logger
# def greet():
#     print("Hello, Good Morning")

# greet()

@logger
def add(num1, num2):
    return num1+num2

print(add(1, 3))