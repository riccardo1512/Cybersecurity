import requests

url = 'http://web-09.challs.olicyber.it/login'
myobj = {'username': 'admin', 'password' : 'admin'}

x = requests.post(url, json = myobj)

print(x.text)