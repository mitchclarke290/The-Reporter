import urllib.request, urllib.parse, json
from pathlib import Path

env_path = Path.home() / '.openclaw' / '.env'
token = None
for line in env_path.read_text().splitlines():
    if line.startswith('META_ACCESS_TOKEN='):
        token = line.split('=', 1)[1].strip()

url = f'https://graph.facebook.com/v20.0/me/adaccounts?access_token={token}&limit=100'
req = urllib.request.Request(url)
try:
    with urllib.request.urlopen(req) as resp:
        adacts = json.loads(resp.read().decode())
        print('Available ad accounts:')
        for d in adacts.get('data', []):
            print(f"  id: {d.get('id')} | name: {d.get('name')}")
except urllib.error.HTTPError as e:
    print('Error listing adaccounts:', e.code, e.read().decode())
