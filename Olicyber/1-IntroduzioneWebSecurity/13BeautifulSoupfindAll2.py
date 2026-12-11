import requests
from bs4 import BeautifulSoup

x = requests.get('http://web-13.challs.olicyber.it/')

#print(x.text)

soup = BeautifulSoup(x.text, 'html.parser')
spansRed = soup.find_all('span', 'red')

flag = ''.join(s.text for s in spansRed)
print(f'flag{{{flag}}}')