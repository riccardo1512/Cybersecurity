"""
Web 10 - HTTP: il metodo OPTIONS e metodi non supportati
Obiettivo: scoprire i verbi supportati tramite OPTIONS (header Allow) e provare un verbo imprevisto.
Perché facciamo così: OPTIONS mostra i metodi ammessi dal server; inviare metodi inattesi (PUT, PATCH, ecc.)
può causare comportamenti anomali o risposte/header nascosti su server configurati male.
"""

import requests

r = requests.options('http://web-10.challs.olicyber.it/')
print(r.headers)




url = 'http://web-10.challs.olicyber.it/'

# PUT
r = requests.put(url)
print(f"--- PUT --- Status: {r.status_code}")
print(r.text)
print(r.headers)

# PATCH
r = requests.patch(url)
print(f"--- PATCH --- Status: {r.status_code}")
print(r.text)
print(r.headers)

# DELETE
r = requests.delete(url)
print(f"--- DELETE --- Status: {r.status_code}")
print(r.text)
print(r.headers)

# TRACE
r = requests.request('TRACE', url)
print(f"--- TRACE --- Status: {r.status_code}")
print(r.text)
print(r.headers)

# CONNECT
r = requests.request('CONNECT', url)
print(f"--- CONNECT --- Status: {r.status_code}")
print(r.text)
print(r.headers)

# Un paio di metodi non standard/obsoleti per far crashare i server
r = requests.request('PROPFIND', url)
print(f"--- PROPFIND --- Status: {r.status_code}")
print(r.text)
print(r.headers)

r = requests.request('DEBUG', url)
print(f"--- DEBUG --- Status: {r.status_code}")
print(r.text)
print(r.headers)

r = requests.request('TRACK', url)
print(f"--- TRACK --- Status: {r.status_code}")
print(r.text)
print(r.headers)

r = requests.request('INVALID_METHOD', url)
print(f"--- INVALID_METHOD --- Status: {r.status_code}")
print(r.text)
print(r.headers)



######################################àà

# Lista di tutti i metodi da provare
methods = [
    'PUT', 'PATCH', 'DELETE', 
    'TRACE', 'CONNECT', 'PROPFIND', 
    'DEBUG', 'TRACK', 'INVALID_METHOD'
]

for m in methods:
    r = requests.request(m, url)
    
    print(f"=== {m} ===")
    print(f"Status: {r.status_code}")
    
    # Stampa gli header (dove potrebbe nascondersi la flag)
    print("Headers:")
    for k, v in r.headers.items():
        print(f"  {k}: {v}")
        
    # Stampa il corpo della risposta
    print("Body:")
    print(r.text.strip())
    
    # Separatore per rendere l'output leggibile
    print("\n" + "="*40 + "\n")