import requests

url = 'http://gabibbo-says.challs.olicyber.it/'
data={'gabibbo': 'angry'}

x = requests.post(url, data=data)

print(x.text)