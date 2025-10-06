# # Set is mutable, Unique, Unordered
# dice = { 1, 2, 3, 4, 5, 6, 6, 3, 57, 5, 5, 5}
# # Set is mutable
# print(dice)


# dice.add(100)
# print(dice)

# # dice.clear()
# # print(dice)

# dice.add('Robot')
# print(dice)

# dice.pop()
# print(dice)

# dice.remove('Robot')
# print(dice)

def count_unique_words(text):
    words = text.split()
    unique_words = set(words)
    return len(unique_words)

# Example usage:
print(count_unique_words("hello world hello"))  # Output: 2

dice = { 1, 2, 3, 4, 5, 6, 6, 3, 57, 5, 5, 5}
print(type(dice))
x = list(dice)
print(type(x))