"""
Web 05 - HTTP: cookie manuale
Obiettivo: ottenere /flag inviando il cookie password=admin.
Perché facciamo così: i cookie sono dati chiave-valore scambiati negli header HTTP spesso usati per
autenticazione; il parametro cookies={'password': 'admin'} permette di inviarli manualmente nella richiesta.
"""

import requests

x = requests.get('http://web-05.challs.olicyber.it/flag', cookies={'password': 'admin'})

print(x.text)