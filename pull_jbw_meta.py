import urllib.request, urllib.parse, json
from pathlib import Path

env_path = Path.home() / ".openclaw" / ".env"
token = None
for line in env_path.read_text().splitlines():
    if line.startswith("META_ACCESS_TOKEN="):
        token = line.split("=", 1)[1].strip()

act = "265752591"
windows = {
    "nov": {"since": "2026-11-01", "until": "2026-11-14"},
    "oct": {"since": "2026-10-18", "until": "2026-10-31"}
}

results = {}

for w, trange in windows.items():
    # Account level
    url = f"https://graph.facebook.com/v20.0/act_{act}/insights?" + urllib.parse.urlencode({
        "access_token": token,
        "time_range": json.dumps(trange),
        "fields": "spend,impressions,clicks,ctr,cpc,actions,action_values"
    })
    try:
        with urllib.request.urlopen(urllib.request.Request(url), timeout=20) as resp:
            data = json.loads(resp.read().decode()).get("data", [])
            results[f"{w}_account"] = data[0] if data else {}
    except Exception as e:
        results[f"{w}_account"] = {"error": str(e)}

    # Campaign level
    url_camp = f"https://graph.facebook.com/v20.0/act_{act}/insights?" + urllib.parse.urlencode({
        "access_token": token,
        "time_range": json.dumps(trange),
        "level": "campaign",
        "fields": "campaign_name,spend,impressions,clicks,ctr,cpc,actions"
    })
    try:
        with urllib.request.urlopen(urllib.request.Request(url_camp), timeout=20) as resp:
            data = json.loads(resp.read().decode()).get("data", [])
            results[f"{w}_campaigns"] = data
    except Exception as e:
        results[f"{w}_campaigns"] = {"error": str(e)}

with open("jbw_meta_biweekly.json", "w") as f:
    json.dump(results, f, indent=2)

print("Saved jbw_meta_biweekly.json successfully!")
