"""
Web 03 - HTTP: richiesta GET con header manuale
Obiettivo: accedere a /flag inviando l'header non-standard X-Password: admin.
Perché facciamo così: gli header trasportano metadati (o autenticazioni custom con prefisso X-);
con headers={'X-Password': 'admin'} aggiungiamo l'header richiesto dalla challenge alla richiesta GET.
"""

import requests

x = requests.get('http://web-03.challs.olicyber.it/flag', headers={'X-Password': 'admin'}) 

print(x.text)