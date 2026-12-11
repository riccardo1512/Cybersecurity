import requests
from bs4 import BeautifulSoup

x = requests.get('http://web-12.challs.olicyber.it/')

soup = BeautifulSoup(x.text, 'html.parser')
paragrafi = soup.find_all('p')

print(paragrafi[1].text)