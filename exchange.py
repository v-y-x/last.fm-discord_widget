import requests


REDIRECT = 'https://discord.com'

data = {
    "client_id" : CLIENT_ID,
    "client_secret": CLIENT_SECRET,
    "grant_type": 'authorization_code',
    "code": CODE,
    'redirect_uri': REDIRECT
}

r = requests.post('https://discord.com/api/oauth2/token', data=data)
print(r.json())
