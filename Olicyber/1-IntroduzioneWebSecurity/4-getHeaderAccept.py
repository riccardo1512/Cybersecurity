"""
Web 04 - HTTP: l'header Accept
Obiettivo: richiedere /users in formato application/xml invece del default application/json.
Perché facciamo così: l'header Accept indica al server quale rappresentazione MIME preferiamo;
a volte una rappresentazione alternativa (XML) espone campi/segreti filtrati nella versione di default (JSON).
"""

import requests

x = requests.get('http://web-04.challs.olicyber.it/users', headers={'Accept': 'application/xml'}) # default = application/json

print(x.text)


print("\n\n=== DEFAULT ACCEPT APPLICATION/JSON ===\n\n")
x = requests.get('http://web-04.challs.olicyber.it/users') # default = application/json

print(x.text)