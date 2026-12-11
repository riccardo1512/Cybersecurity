"""
Web 06 - HTTP: ricevere un cookie di sessione
Obiettivo: visitare prima /token per ricevere un cookie di sessione e poi accedere a /flag.
Perché facciamo così: requests.get() è stateless e scarta i cookie ricevuti; requests.Session()
salva invece automaticamente i cookie impostati dal server e li riallega alle richieste successive (come un browser).
"""

import requests

s = requests.Session()


r = s.get('http://web-06.challs.olicyber.it/token')
r = s.get('http://web-06.challs.olicyber.it/flag')

print(r.text)


print("\n\n=== REQUEST WITHOUT SESSION ===")

x = requests.get('http://web-06.challs.olicyber.it/token')
x = requests.get('http://web-06.challs.olicyber.it/flag')

print(x.text)