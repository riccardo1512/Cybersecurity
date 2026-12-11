"""
Web 13 - BeautifulSoup: filtrare elementi per classe e concatenare
Obiettivo: trovare tutte le lettere evidenziate in rosso (<span class="red">) e unirle nella flag.
Perché facciamo così: find_all('span', 'red') filtra solo gli <span> con classe CSS 'red';
''.join(s.text for s in spansRed) concatena il testo di ciascun tag in un'unica stringa, a cui
aggiungiamo la cornice flag{...} richiesta dalla traccia.
"""

import requests
from bs4 import BeautifulSoup

x = requests.get('http://web-13.challs.olicyber.it/')

#print(x.text)

soup = BeautifulSoup(x.text, 'html.parser')
spansRed = soup.find_all('span', 'red')

flag = ''.join(s.text for s in spansRed)
print(f'flag{{{flag}}}')