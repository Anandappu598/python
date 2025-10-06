import requests

response = requests.get('https://jsonplaceholder.typicode.com/posts/2')

with open('response.txt', 'a') as file:
    data = response.text
    file.write('\n')
    file.write(data)