import json
from datetime import datetime
from collections import defaultdict

# 1. Analyze Google Changes
google_data = json.load(open("auto_image_google_changes.json"))
print(f"Total Google records: {len(google_data)}")

# Inspect dates and structure
google_by_month = defaultdict(list)
google_campaigns = set()
users = set()

for r in google_data:
    dt = r.get("datetime", "")
    user = r.get("user", "")
    camp = r.get("campaign", "")
    ch = r.get("changes", "")
    users.add(user)
    if camp: google_campaigns.add(camp)
    
    # Parse month
    # Examples: 'Nov 6, 2026, 4:00:06 PM', 'Oct 21, 2026...'
    m = dt.split()[0] if dt else "Unknown"
    google_by_month[m].append(r)

print("Google changes by month:", {m: len(rows) for m, rows in google_by_month.items()})
print("Google users:", users)
print("Google active campaigns count:", len(google_campaigns))

# 2. Analyze Meta Changes
meta_data = json.load(open("auto_image_meta_changes.json"))
meta_by_month = defaultdict(list)
meta_event_types = defaultdict(int)

for act_id, acc in meta_data.items():
    name = acc["name"]
    activities = acc["activities"]
    print(f"\nMeta Account {name}: {len(activities)} activities")
    for a in activities:
        etype = a.get("event_type")
        ttype = a.get("translated_event_type")
        meta_event_types[f"{etype} ({ttype})"] += 1
        etime = a.get("event_time", "")
        # Parse month from ISO: 2026-11-08T...
        try:
            m_str = datetime.fromisoformat(etime.replace("+0000", "+00:00")).strftime("%B %Y")
        except:
            m_str = "Unknown"
        meta_by_month[m_str].append((name, a))

print("\nMeta changes by month:", {m: len(rows) for m, rows in meta_by_month.items()})
print("\nTop Meta event types:")
for k, v in sorted(meta_event_types.items(), key=lambda x: x[1], reverse=True)[:15]:
    print(f"  {k}: {v}")
