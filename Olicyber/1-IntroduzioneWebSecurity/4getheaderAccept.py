import requests

x = requests.get('http://web-04.challs.olicyber.it/users', headers={'Accept': 'application/xml'}) # default = application/json

print(x.text)


print("\n\n=== DEFAULT ACCEPT APPLICATION/JSON ===\n\n")
x = requests.get('http://web-04.challs.olicyber.it/users') # default = application/json

print(x.text)