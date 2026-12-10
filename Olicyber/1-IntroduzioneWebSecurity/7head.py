import requests

x = requests.head('http://web-07.challs.olicyber.it/')

print(x.headers)