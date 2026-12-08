import requests

x = requests.get('http://roller.challs.olicyber.it')
print(x.text)
x = requests.get('http://roller.challs.olicyber.it/get_flag.php', allow_redirects=False)

print(x.text)