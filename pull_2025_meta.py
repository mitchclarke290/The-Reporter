import urllib.request, urllib.parse, json
from pathlib import Path

env_path = Path.home() / ".openclaw" / ".env"
token = None
for line in env_path.read_text().splitlines():
    if line.startswith("META_ACCESS_TOKEN="):
        token = line.split("=", 1)[1].strip()

meta_accounts = [
    "1219422206571286",
    "792421050533636",
    "1012298278019207",
    "947079085996872",
    "634988968179362"
]

months = [
    ("May 2025", "2025-05-01", "2025-05-31"),
    ("Jun 2025", "2025-06-01", "2025-06-30"),
    ("Jul 2025", "2025-07-01", "2025-07-31"),
    ("Aug 2025", "2025-08-01", "2025-08-31"),
    ("Sep 2025", "2025-09-01", "2025-09-30"),
    ("Oct 2025", "2025-10-01", "2025-10-31"),
    ("Nov 2025", "2025-11-01", "2025-11-30"),
]

results = {}

for act in meta_accounts:
    # Get account name
    url_info = f"https://graph.facebook.com/v20.0/act_{act}?" + urllib.parse.urlencode({
        "access_token": token,
        "fields": "name,account_status"
    })
    name = "Unknown"
    try:
        with urllib.request.urlopen(urllib.request.Request(url_info), timeout=15) as resp:
            info = json.loads(resp.read().decode())
            name = info.get("name", "Unknown")
    except Exception as e:
        name = f"ERROR: {e}"
        
    print(f"\nAccount {act} ({name}):")
    results[act] = {"name": name, "spend": {}}

    for m_label, start, end in months:
        url_spend = f"https://graph.facebook.com/v20.0/act_{act}/insights?" + urllib.parse.urlencode({
            "access_token": token,
            "time_range": json.dumps({"since": start, "until": end}),
            "fields": "spend"
        })
        try:
            with urllib.request.urlopen(urllib.request.Request(url_spend), timeout=15) as resp:
                data = json.loads(resp.read().decode()).get("data", [])
                spend = float(data[0].get("spend", 0.0)) if data else 0.0
                results[act]["spend"][m_label] = spend
                print(f"  {m_label}: ${spend:,.2f}")
        except Exception as e:
            print(f"  {m_label}: ERROR {e}")
            results[act]["spend"][m_label] = f"ERROR: {e}"

with open("meta_2025_spend.json", "w") as f:
    json.dump(results, f, indent=2)

print("\nSaved meta_2025_spend.json successfully!")
