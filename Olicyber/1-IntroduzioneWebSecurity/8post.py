"""
Web 08 - HTTP: richiesta POST tradizionale (form)
Obiettivo: fare login su /login inviando username=admin e password=admin come form HTML.
Perché facciamo così: il parametro data= di requests.post() codifica automaticamente il dizionario
nel formato tradizionale dei form web (application/x-www-form-urlencoded).
"""

import requests

url = 'http://web-08.challs.olicyber.it/login'
myobj = {'username': 'admin', 'password' : 'admin'}

x = requests.post(url, data = myobj)

print(x.text)