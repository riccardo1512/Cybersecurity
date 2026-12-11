import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

base = 'http://web-16.challs.olicyber.it/'
s = requests.Session()

da_visitare = [base]
visitate = set()

while da_visitare:
    url = da_visitare.pop()
    if url in visitate:
        continue
    visitate.add(url)

    r = s.get(url)
    soup = BeautifulSoup(r.text, 'html.parser')

    h1 = soup.find('h1')
    if h1 and 'flag{' in h1.text:
        print('Trovata su:', url)
        print(h1.text)
        break

    for a in soup.find_all('a'):
        href = a.get('href')
        if href:
            prossimo = urljoin(url, href)
            if prossimo.startswith(base) and prossimo not in visitate:
                da_visitare.append(prossimo)
