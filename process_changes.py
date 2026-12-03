import subprocess, json, urllib.request, urllib.parse, os, sys
from pathlib import Path
from datetime import datetime

# 1. Fetch Google Changes from Spreadsheet
print("Fetching Google Ads change history from Google Sheets...")
cmd = [
    "gog", "sheets", "get",
    "1_A7kGgh_Swmq3QYHn0RJtR9Q0UnRwHPQ7S-OCy4SG3I",
    "'Change history report'!A3:E1250",
    "--account", "mitchell@adaptingsocial.com",
    "-j"
]
res = subprocess.run(cmd, capture_output=True, text=True, check=True)
sheet_data = json.loads(res.stdout)
google_rows = sheet_data.get("values", [])
print(f"Total Google change history rows retrieved: {len(google_rows)}")

# Filter Google changes since June 1, 2026
parsed_google = []
header = google_rows[0] if google_rows else []
for r in google_rows[1:]:
    if not r: continue
    dt_str = r[0] if len(r) > 0 else ""
    user = r[1] if len(r) > 1 else ""
    campaign = r[2] if len(r) > 2 else ""
    ad_group = r[3] if len(r) > 3 else ""
    changes = r[4] if len(r) > 4 else ""
    parsed_google.append({
        "datetime": dt_str,
        "user": user,
        "campaign": campaign,
        "ad_group": ad_group,
        "changes": changes
    })

with open("auto_image_google_changes.json", "w") as f:
    json.dump(parsed_google, f, indent=2)

print(f"Saved {len(parsed_google)} parsed Google changes to auto_image_google_changes.json")

# 2. Fetch Meta Activities since June 1, 2026
print("\nFetching Meta Ads activities since June 1, 2026...")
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
meta_results = {}

for act_id, act_name in meta_accounts.items():
    print(f"Querying Meta account {act_name} ({act_id})...")
    activities = []
    url = f"https://graph.facebook.com/v20.0/act_{act_id}/activities?" + urllib.parse.urlencode({
        "access_token": token,
        "since": str(since_timestamp),
        "limit": "100",
        "fields": "event_time,event_type,object_name,object_type,translated_event_type,extra_data"
    })
    
    while url:
        try:
            req = urllib.request.Request(url)
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode())
                items = data.get("data", [])
                activities.extend(items)
                paging = data.get("paging", {})
                url = paging.get("next")
                if not items:
                    break
        except Exception as e:
            print(f"Error fetching {act_id}: {e}")
            break
            
    print(f"Retrieved {len(activities)} activities for {act_name}")
    meta_results[act_id] = {
        "name": act_name,
        "activities": activities
    }

with open("auto_image_meta_changes.json", "w") as f:
    json.dump(meta_results, f, indent=2)

print("Saved all Meta activities to auto_image_meta_changes.json successfully!")
