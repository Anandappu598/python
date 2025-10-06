# import math
# sort_list = lambda num: sorted(num)
# print(sort_list((10,85,1,41,20)))

# prime = lambda num: all(num % i != 0 for i in range(2,int(num ** 0.5)+1)) if num > 1 else False

# numbers = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15]
# prime_numbers = list(filter(prime, numbers))

# print(prime_numbers)



# gcd_lambda = lambda a, b: math.gcd(a, b)
# print(gcd_lambda(48, 18))  




# import time

# def log_execution_time(func):
#     def wrapper(*args, **kwargs):
#         start = time.time()
#         result = func(*args, **kwargs)
#         end = time.time()
#         print(f"{func.__name__} executed in {end - start:.4f} seconds")
#         return result
#     return wrapper

# @log_execution_time
# def sample_function():
#     time.sleep(2)

# sample_function()


# def count_calls(func):
#     def wrapper(*args, **kwargs):
#         wrapper.calls += 1
#         print(f"{func.__name__} has been called {wrapper.calls} times")
#         return func(*args, **kwargs)
#     wrapper.calls = 0
#     return wrapper

# @count_calls
# def greet():
#     print("Hello!")

# greet()
# greet()



# Write a program that attempts to divide numbers from a list by a user input, handling ZeroDivisionError and ValueError
def di (num1 ):
    try:
        u = input('enter a number to divide')
        div = float(u)
        num1 / div
    except (ZeroDivisionError,ValueError) as e:
        print('number cant be divisible',e)
    finally:
        print('somehow executed')

result = di(10)
print(result)


from collections import Counter
import re

def top_5_words(filename):
    with open(filename, 'r') as file:
        text = file.read().lower().upper()
        words = re.findall(r'\b\w+\b', text)
        word_counts = Counter(words)
        top_words = word_counts.most_common(5)
        for word, count in top_words:
            print(f"{word}: {count}")

# Example usage
top_5_words('sample.txt')

with open("user_input.txt", "a") as file:
    while True:
        user_input = input("Enter text (type 'STOP' to end): ")
        if user_input == "STOP":
            break
        file.write(user_input + "\n")


import glob

unique_lines = set()

# Assuming all text files are in the current directory
for filename in glob.glob("*.txt"):
    with open(filename, "r") as file:
        for line in file:
            unique_lines.add(line.strip())

# Write the unique lines to a new file
with open("merged_output.txt", "w") as output_file:
    for line in sorted(unique_lines):
        output_file.write(line + "\n")


import time

def read_file_with_retries(filename, max_retries=3):
    attempts = 0
    while attempts < max_retries:
        try:
            with open(filename, 'r') as file:
                content = file.read()
                print("File read successfully.")
                return content
        except Exception as e:
            attempts += 1
            print(f"Attempt {attempts} failed: {e}")
            time.sleep(1)  # Optional: wait before retrying
    raise Exception(f"Failed to read file after {max_retries} attempts.")

# Example usage
try:
    data = read_file_with_retries("example.txt")
except Exception as final_error:
    print(f"Final error: {final_error}")

