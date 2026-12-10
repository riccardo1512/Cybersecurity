import requests

s = requests.Session()


r = s.get('http://web-06.challs.olicyber.it/token')
r = s.get('http://web-06.challs.olicyber.it/flag')

print(r.text)


print("\n\n=== REQUEST WITHOUT SESSION ===")

x = requests.get('http://web-06.challs.olicyber.it/token')
x = requests.get('http://web-06.challs.olicyber.it/flag')

print(x.text)