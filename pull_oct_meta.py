import urllib.request, urllib.parse, json
from pathlib import Path

env_path = Path.home() / '.openclaw' / '.env'
token = None
for line in env_path.read_text().splitlines():
    if line.startswith('META_ACCESS_TOKEN='):
        token = line.split('=', 1)[1].strip()

accounts = [
    '1141826954733524', # Higgins Hauling
    '660415213082390',  # Waterproofing Pros
    '1150042562669852', # Simply Solar
    '2698559333823670', # Ficarro's Collision
    '515404955873939',  # Radiator Grille Store
    '974639777112151',  # Uncle Mike's
    '265752591',        # Jenkinson's Boardwalk
    '792421050533636',  # Auto Image
    '1219422206571286', # Auto Image
    '2028558907792338', # Auto Image
    '3660693583978676', # RC Performance
    '2496854543818716', # Station Athletics
]

windows = {
    'oct': {'since': '2026-10-01', 'until': '2026-10-31'},
    'sep': {'since': '2026-09-01', 'until': '2026-09-30'}
}

results = {}

for act in accounts:
    print(f'Fetching Meta account {act}...')
    results[act] = {}
    for wname, trange in windows.items():
        # Account level
        url = f'https://graph.facebook.com/v20.0/act_{act}/insights?' + urllib.parse.urlencode({
            'access_token': token,
            'time_range': json.dumps(trange),
            'fields': 'spend,impressions,clicks,cpc,cpm,ctr,actions,action_values'
        })
        try:
            with urllib.request.urlopen(urllib.request.Request(url), timeout=20) as resp:
                data = json.loads(resp.read().decode()).get('data', [])
                results[act][f'{wname}_account'] = data[0] if data else {}
        except Exception as e:
            results[act][f'{wname}_account'] = {'error': str(e)}

        # Campaign level
        url_camp = f'https://graph.facebook.com/v20.0/act_{act}/insights?' + urllib.parse.urlencode({
            'access_token': token,
            'time_range': json.dumps(trange),
            'level': 'campaign',
            'fields': 'campaign_name,spend,impressions,clicks,ctr,cpc,actions,action_values'
        })
        try:
            with urllib.request.urlopen(urllib.request.Request(url_camp), timeout=20) as resp:
                data = json.loads(resp.read().decode()).get('data', [])
                results[act][f'{wname}_campaigns'] = data
        except Exception as e:
            results[act][f'{wname}_campaigns'] = {'error': str(e)}

with open('oct_meta_results.json', 'w') as f:
    json.dump(results, f, indent=2)

print('Saved oct_meta_results.json successfully')
