import requests

url = "http://frittomisto.challs.olicyber.it/api/register"
data = {
    "username": "aeaeaeaeae",
    "password": "aeaeaeaeae",
    "invite": "0123456789"  # o qualsiasi cosa, o String.fromCharCode(0..9) se il server controlla
}
r = requests.post(url, json=data)
print(r.text)