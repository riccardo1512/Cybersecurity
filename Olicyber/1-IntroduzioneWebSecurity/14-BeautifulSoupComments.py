"""
Web 14 - BeautifulSoup: estrarre commenti HTML
Obiettivo: trovare e stampare i commenti HTML (<!-- ... -->) nascosti nel sorgente della pagina.
Perché facciamo così: BeautifulSoup trasforma i commenti in oggetti della classe Comment (togliendo
<!-- e -->); passando a find_all(string=...) una funzione che verifica isinstance(text, Comment)
isoliamo solo i commenti ignorando il testo normale della pagina.
"""

import requests
from bs4 import BeautifulSoup, Comment

x = requests.get('http://web-14.challs.olicyber.it/')

soup = BeautifulSoup(x.text, 'html.parser')
commenti = soup.find_all(string=lambda text: isinstance(text, Comment))

for c in commenti:
    print(c)