import urllib.request, urllib.parse, json, os, sys
from pathlib import Path
from datetime import datetime

env_path = Path.home() / ".openclaw" / ".env"
token = None
for line in env_path.read_text().splitlines():
    if line.startswith("META_ACCESS_TOKEN="):
        token = line.split("=", 1)[1].strip()

meta_accounts = {
    "2028558907792338": "Auto Image | Main Locations",
    "792421050533636": "Auto Image | Tinton Falls",
    "1219422206571286": "Auto Image Sea Girt | Evolution Auto Spa"
}

since_timestamp = int(datetime(2026, 6, 1).timestamp())
print(f"Fetching Meta activities since {since_timestamp} (2026-06-01)...")

meta_results = {}

for act_id, act_name in meta_accounts.items():
    print(f"\nQuerying {act_name} ({act_id})...")
    activities = []
    url = f"https://graph.facebook.com/v20.0/act_{act_id}/activities?" + urllib.parse.urlencode({
        "access_token": token,
        "since": str(since_timestamp),
        "limit": "100",
        "fields": "event_time,event_type,object_name,object_type,translated_event_type,extra_data"
    })
    
    page = 1
    while url:
        try:
            req = urllib.request.Request(url)
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode())
                items = data.get("data", [])
                activities.extend(items)
                print(f"  Page {page}: got {len(items)} items (total: {len(activities)})")
                paging = data.get("paging", {})
                url = paging.get("next")
                page += 1
                if not items or page > 50:
                    break
        except Exception as e:
            print(f"  Error on page {page}: {e}")
            break
            
    meta_results[act_id] = {
        "name": act_name,
        "activities": activities
    }

with open("auto_image_meta_changes.json", "w") as f:
    json.dump(meta_results, f, indent=2)

print("\nSuccessfully saved auto_image_meta_changes.json!")
