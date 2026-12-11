"""
Web 02 - HTTP: richiesta GET con query string
Obiettivo: richiedere /server-records passando il parametro GET id=flag.
Perché facciamo così: params={'id': 'flag'} fa costruire automaticamente a requests la query string
(?id=flag) sull'URL, utile per parametrizzare una richiesta GET senza concatenare stringhe a mano.
"""

import requests

x = requests.get('http://web-02.challs.olicyber.it/server-records', params={'id': 'flag'}) 

print(x.text)