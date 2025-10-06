data = ''

# with open('sample.txt', 'r') as f:
#     data = f.read()

# with open('file_write.txt', 'w') as f:
#     f.write(data)

with open('file_write.txt', 'a') as f:
    f.write('\nAdded new line of text.')

with open('readme.txt','w') as file:
    file.write('hi this that')