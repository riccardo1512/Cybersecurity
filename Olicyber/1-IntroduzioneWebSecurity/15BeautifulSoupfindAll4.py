import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = 'http://web-15.challs.olicyber.it/'
x = requests.get(url)

soup = BeautifulSoup(x.text, 'html.parser')

risorse = []
for tag in soup.find_all('link'):
    if tag.get('href'):
        risorse.append(tag.get('href'))
for tag in soup.find_all('script'):
    if tag.get('src'):
        risorse.append(tag.get('src'))

for r in risorse:
    resp = requests.get(urljoin(url, r))
    if 'flag{' in resp.text:
        print(r)
        print(resp.text)