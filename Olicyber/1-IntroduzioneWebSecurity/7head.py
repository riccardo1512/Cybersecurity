"""
Web 07 - HTTP: il metodo HEAD
Obiettivo: inviare una richiesta HEAD alla radice (/) e leggere gli header restituiti dal server.
Perché facciamo così: HEAD chiede solo gli header senza scaricare il body; un server mal configurato
può esporre negli header di una HEAD informazioni o flag assenti in una normale GET.
"""

import requests

x = requests.head('http://web-07.challs.olicyber.it/')

print(x.headers)