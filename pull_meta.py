import urllib.request, urllib.parse, json
from pathlib import Path

env_path = Path.home() / '.openclaw' / '.env'
token = None
for line in env_path.read_text().splitlines():
    if line.startswith('META_ACCESS_TOKEN='):
        token = line.split('=', 1)[1].strip()

accounts = [
    '2698559333823670',
    '515404955873939',
    '974639777112151',
    '792421050533636',
    '1219422206571286',
    '2028558907792338',
    '3660693583978676',
    '2496854543818716',
    '1141826954733524',
    '660415213082390',
    '1150042562669852'
]

windows = {
    'sep': {'since': '2026-09-01', 'until': '2026-09-30'},
    'aug': {'since': '2026-08-01', 'until': '2026-08-31'}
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
            with urllib.request.urlopen(urllib.request.Request(url), timeout=15) as resp:
                data = json.loads(resp.read().decode()).get('data', [])
                results[act][f'{wname}_account'] = data[0] if data else {}
        except Exception as e:
            results[act][f'{wname}_account'] = {'error': str(e)}

        # Campaign level
        url_camp = f'https://graph.facebook.com/v20.0/act_{act}/insights?' + urllib.parse.urlencode({
            'access_token': token,
            'time_range': json.dumps(trange),
            'level': 'campaign',
            'fields': 'campaign_name,spend,impressions,clicks,ctr,actions,action_values'
        })
        try:
            with urllib.request.urlopen(urllib.request.Request(url_camp), timeout=15) as resp:
                data = json.loads(resp.read().decode()).get('data', [])
                results[act][f'{wname}_campaigns'] = data
        except Exception as e:
            results[act][f'{wname}_campaigns'] = {'error': str(e)}

with open('meta_metrics_all.json', 'w') as f:
    json.dump(results, f, indent=2)

print('Saved meta_metrics_all.json successfully')
