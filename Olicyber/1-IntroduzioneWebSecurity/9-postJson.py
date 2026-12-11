"""
Web 09 - HTTP: richiesta POST con body JSON
Obiettivo: fare login su /login inviando {"username": "admin", "password": "admin"} in formato JSON.
Perché facciamo così: il parametro json= di requests.post() serializza automaticamente il dizionario
in JSON e imposta l'header Content-Type: application/json (usato dalle API moderne al posto dei form).
"""

import requests

url = 'http://web-09.challs.olicyber.it/login'
myobj = {'username': 'admin', 'password' : 'admin'}

x = requests.post(url, json = myobj)

print(x.text)