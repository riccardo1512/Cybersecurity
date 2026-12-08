import requests

x = requests.get('http://cma.challs.olicyber.it/home.php', allow_redirects=False)
print(x.text)
#x = requests.get('http://cma.challs.olicyber.it/home.php')

print(x.text)