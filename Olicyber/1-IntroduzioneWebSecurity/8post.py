import requests

url = 'http://web-08.challs.olicyber.it/login'
myobj = {'username': 'admin', 'password' : 'admin'}

x = requests.post(url, data = myobj)

print(x.text)