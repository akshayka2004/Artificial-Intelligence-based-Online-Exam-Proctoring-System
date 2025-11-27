import urllib.request
import json

url = 'http://127.0.0.1:5000/login_data'
data = {'email':'admin@example.com', 'password':'password'}
jsondata = json.dumps(data).encode('utf-8')

req = urllib.request.Request(url, data=jsondata, headers={'Content-Type': 'application/json'})
try:
    with urllib.request.urlopen(req) as response:
        print(response.read().decode('utf-8'))
except Exception as e:
    print(e)
