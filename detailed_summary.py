import json
from collections import defaultdict
from datetime import datetime

google_data = json.load(open("auto_image_google_changes.json"))
meta_data = json.load(open("auto_image_meta_changes.json"))

print("=== GOOGLE ADS DETAILED BREAKDOWN ===")

# Categorize Google by month and topic
months_order = ["Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]
google_monthly = defaultdict(lambda: defaultdict(list))

for r in google_data:
    dt = r.get("datetime", "")
    camp = r.get("campaign", "")
    ch = r.get("changes", "")
    m = dt.split()[0] if dt else "Unknown"
    
    # Identify type of change
    ch_lower = ch.lower()
    if "budget" in ch_lower:
        cat = "Budgets"
    elif "bid" in ch_lower or "target cpa" in ch_lower or "strategy" in ch_lower:
        cat = "Bidding & Bids"
    elif "negative" in ch_lower or "keyword" in ch_lower:
        cat = "Keywords & Negatives"
    elif "geo" in ch_lower or "location" in ch_lower or "proximity" in ch_lower or "cit" in ch_lower:
        cat = "Geographic & Radius Targeting"
    elif "status" in ch_lower or "paused" in ch_lower or "enabled" in ch_lower or "created" in ch_lower or "campaign" in ch_lower:
        cat = "Campaign & Ad Group Lifecycle"
    elif "asset" in ch_lower or "headline" in ch_lower or "ad" in ch_lower:
        cat = "Ads & Creative Assets"
    else:
        cat = "Account & Settings"
        
    google_monthly[m][cat].append({"datetime": dt, "campaign": camp, "change": ch})

for m in months_order:
    print(f"\n--- Google {m} 2026 ---")
    for cat, items in google_monthly[m].items():
        print(f"  {cat}: {len(items)} changes")
        # Print a few sample changes
        for sample in items[:2]:
            ch_snippet = sample['change'].replace('\n', ' ')[:100]
            print(f"    - [{sample['campaign'] or 'Account'}] {ch_snippet}")

print("\n=== META ADS DETAILED BREAKDOWN ===")
meta_monthly = defaultdict(lambda: defaultdict(list))

for act_id, acc in meta_data.items():
    name = acc["name"]
    for a in acc["activities"]:
        etime = a.get("event_time", "")
        etype = a.get("event_type", "")
        ttype = a.get("translated_event_type", "")
        obj_name = a.get("object_name", "")
        obj_type = a.get("object_type", "")
        extra = a.get("extra_data", "")
        
        try:
            m_str = datetime.fromisoformat(etime.replace("+0000", "+00:00")).strftime("%b")
        except:
            m_str = "Unknown"
            
        if "billing" in etype:
            continue # ignore routine payment charges
            
        meta_monthly[m_str][name].append({
            "time": etime,
            "event_type": etype,
            "translated": ttype,
            "object_name": obj_name,
            "object_type": obj_type,
            "extra": extra
        })

for m in months_order:
    print(f"\n--- Meta {m} 2026 ---")
    for acc_name, items in meta_monthly[m].items():
        print(f"  Account {acc_name}: {len(items)} non-billing activities")
        # Group by event type
        ev_types = defaultdict(int)
        for it in items:
            ev_types[it["translated"]] += 1
        print(f"    Event breakdown: {dict(ev_types)}")
