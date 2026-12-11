import requests
from bs4 import BeautifulSoup, Comment

x = requests.get('http://web-14.challs.olicyber.it/')

soup = BeautifulSoup(x.text, 'html.parser')
commenti = soup.find_all(string=lambda text: isinstance(text, Comment))

for c in commenti:
    print(c)