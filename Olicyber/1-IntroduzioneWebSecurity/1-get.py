"""
Web 01 - HTTP: una semplice richiesta GET
Obiettivo: ottenere il testo della risorsa radice (/) su http://web-01.challs.olicyber.it/.
Perché facciamo così: GET è il verbo HTTP base per richiedere una risorsa; requests.get() invia
la richiesta e x.text contiene il corpo testuale della risposta del server.
"""

import requests

x = requests.get('http://web-01.challs.olicyber.it/')

print(x.text)