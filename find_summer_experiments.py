import json
import re

google_data = json.load(open("auto_image_google_changes.json"))
meta_data = json.load(open("auto_image_meta_changes.json"))

print("=== SEARCHING GOOGLE ADS FOR SUMMER TINTON / SEA GIRT EXPERIMENTS ===")

summer_months = ["Jun", "Jul", "Aug", "Sep"]
google_matches = []

for r in google_data:
    dt = r.get("datetime", "")
    camp = r.get("campaign", "")
    ad_group = r.get("ad_group", "")
    changes = r.get("changes", "")
    
    m = dt.split()[0] if dt else ""
    if m not in summer_months:
        continue
        
    text = (camp + " " + ad_group + " " + changes).lower()
    
    is_tf_sg = any(k in text for k in ["tinton", "sea girt", "sg", "tf", "stavbro", "washington blvd"])
    has_experiment = any(k in text for k in ["device", "mobile", "computer", "tablet", "schedule", "proximity", "mile", "radius", "audience", "bid adjustment", "band"])
    
    if is_tf_sg and has_experiment:
        google_matches.append({
            "datetime": dt,
            "campaign": camp,
            "ad_group": ad_group,
            "changes": changes
        })

print(f"Found {len(google_matches)} Google changes matching criteria:")
for g in google_matches:
    print(f"\n[{g['datetime']}] Campaign: {g['campaign']} | Ad Group: {g['ad_group']}")
    for line in g['changes'].split('\n'):
        if line.strip():
            print(f"  {line.strip()}")

print("\n=== SEARCHING META ADS FOR SUMMER TINTON / SEA GIRT EXPERIMENTS ===")
meta_matches = []

for act_id, acc in meta_data.items():
    name = acc["name"]
    for a in acc["activities"]:
        etime = a.get("event_time", "")
        # Filter summer: 2026-06, 2026-07, 2026-08, 2026-09
        if not any(etime.startswith(f"2026-0{m}") for m in [6, 7, 8, 9]):
            continue
            
        obj_name = a.get("object_name", "")
        extra = a.get("extra_data", "")
        ttype = a.get("translated_event_type", "")
        etype = a.get("event_type", "")
        
        all_text = (name + " " + obj_name + " " + extra + " " + ttype).lower()
        
        is_tf_sg = any(k in all_text for k in ["tinton", "sea girt", "sg", "tf", "evolution"])
        has_experiment = any(k in all_text for k in ["radius", "mile", "audience", "schedule", "device", "placement", "budget_scheduling", "targeting", "target_spec"])
        
        if is_tf_sg or (name in ["Auto Image | Tinton Falls", "Auto Image Sea Girt | Evolution Auto Spa"]):
            if any(k in all_text for k in ["radius", "targeting", "schedule", "audience", "device", "spec", "budget"]):
                meta_matches.append({
                    "account": name,
                    "time": etime,
                    "event_type": etype,
                    "translated": ttype,
                    "object_name": obj_name,
                    "extra": extra
                })

print(f"Found {len(meta_matches)} Meta activities matching criteria:")
for m in meta_matches[:30]:
    print(f"\n[{m['time']}] Account: {m['account']} | Event: {m['translated']} | Object: {m['object_name']}")
    if m['extra'] and len(m['extra']) < 300:
        print(f"  Extra: {m['extra']}")
