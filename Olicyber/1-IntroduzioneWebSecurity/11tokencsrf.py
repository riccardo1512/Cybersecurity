import requests

s = requests.Session()

r = s.post(
    'http://web-11.challs.olicyber.it/login',
    json={'username': 'admin', 'password': 'admin'},
)
csrf = r.json()['csrf']

flag = ''
for i in range(4):
    r = s.get(
        'http://web-11.challs.olicyber.it/flag_piece',
        params={'index': i, 'csrf': csrf},
    )
    data = r.json()
    print(i, data)
    csrf = data['csrf']
    flag += data['flag_piece']

print('Flag:', flag)