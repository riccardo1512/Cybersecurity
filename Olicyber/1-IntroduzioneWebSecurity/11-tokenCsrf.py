"""
Web 11 - HTTP: i token CSRF usa e getta
Obiettivo: fare login JSON su /login (ricevendo cookie di sessione + token CSRF) e scaricare i 4 pezzi
della flag da /flag_piece?index=0..3 passando ogni volta il token CSRF aggiornato.
Perché facciamo così: Session() conserva il cookie di sessione, ma il token CSRF non viene inviato in
automatico: va letto dal JSON di risposta (r.json()['csrf']), passato esplicitamente nei params e
aggiornato ad ogni richiesta perché è usa e getta.
"""

import requests

s = requests.Session()

r = s.post(
    'http://web-11.challs.olicyber.it/login',
    json={'username': 'admin', 'password': 'admin'},
)
csrf = r.json()['csrf']

flag = ''
for i in range(4):
    r = s.get(
        'http://web-11.challs.olicyber.it/flag_piece',
        params={'index': i, 'csrf': csrf},
    )
    data = r.json()
    print(i, data)
    csrf = data['csrf']
    flag += data['flag_piece']

print('Flag:', flag)