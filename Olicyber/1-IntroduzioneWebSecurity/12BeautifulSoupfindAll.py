"""
Web 12 - BeautifulSoup: estrarre semplici contenuti (paragrafi)
Obiettivo: estrarre il testo del secondo paragrafo (<p>) della pagina web.
Perché facciamo così: BeautifulSoup trasforma l'HTML in un albero navigabile; find_all('p') restituisce
tutti i tag <p> in una lista e paragrafi[1].text estrae il testo puro del secondo elemento (indice 1).
"""

import requests
from bs4 import BeautifulSoup

x = requests.get('http://web-12.challs.olicyber.it/')

soup = BeautifulSoup(x.text, 'html.parser')
paragrafi = soup.find_all('p')

print(paragrafi[1].text)