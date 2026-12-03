import urllib.request, urllib.parse, json
from pathlib import Path

env_path = Path.home() / '.openclaw' / '.env'
token = None
for line in env_path.read_text().splitlines():
    if line.startswith('META_ACCESS_TOKEN='):
        token = line.split('=', 1)[1].strip()

with open('roster/clients.json') as f:
    roster = json.load(f)

windows = {
    'curr': {'since': '2026-10-09', 'until': '2026-10-22'},
    'prev': {'since': '2026-09-25', 'until': '2026-10-08'}
}

results = {}

for client in roster['clients']:
    cname = client['name']
    mids = client.get('metaAdAccountIds', [])
    if not mids:
        continue
    results[cname] = {}
    for act in mids:
        results[cname][act] = {}
        for wname, trange in windows.items():
            url = f'https://graph.facebook.com/v20.0/act_{act}/insights?' + urllib.parse.urlencode({
                'access_token': token,
                'time_range': json.dumps(trange),
                'fields': 'spend,impressions,clicks,cpc,cpm,ctr,actions,action_values'
            })
            try:
                with urllib.request.urlopen(urllib.request.Request(url), timeout=15) as resp:
                    data = json.loads(resp.read().decode()).get('data', [])
                    results[cname][act][f'{wname}_account'] = data[0] if data else {}
            except urllib.error.HTTPError as e:
                results[cname][act][f'{wname}_account'] = {'error': f'HTTP {e.code}: {e.read().decode()}'}
            except Exception as e:
                results[cname][act][f'{wname}_account'] = {'error': str(e)}

            url_camp = f'https://graph.facebook.com/v20.0/act_{act}/insights?' + urllib.parse.urlencode({
                'access_token': token,
                'time_range': json.dumps(trange),
                'level': 'campaign',
                'fields': 'campaign_name,spend,impressions,clicks,ctr,actions,action_values'
            })
            try:
                with urllib.request.urlopen(urllib.request.Request(url_camp), timeout=15) as resp:
                    data = json.loads(resp.read().decode()).get('data', [])
                    results[cname][act][f'{wname}_campaigns'] = data
            except urllib.error.HTTPError as e:
                results[cname][act][f'{wname}_campaigns'] = {'error': f'HTTP {e.code}'}
            except Exception as e:
                results[cname][act][f'{wname}_campaigns'] = {'error': str(e)}

with open('biweekly_meta_2026-10-23.json', 'w') as f:
    json.dump(results, f, indent=2)

for cname, acts in results.items():
    for act, d in acts.items():
        ca = d.get('curr_account', {})
        pa = d.get('prev_account', {})
        if 'error' in ca:
            print(f'ERROR {cname} ({act}): {ca["error"]}')
        else:
            print(f'OK {cname} ({act}): Curr spend={ca.get("spend", "0")} | Prev spend={pa.get("spend", "0")}')
