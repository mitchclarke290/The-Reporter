#!/usr/bin/env python3
"""Pull Eat Clean Bro 1P Last Click metrics from TripleWhale (/orcabase/api/sql).

Rules:
- Shop ID: eat-clean-bro-llc.myshopify.com
- Table: pixel_joined_tvf (1P Triple Pixel data only, never in-platform conversions)
- Channels: 'google-ads' and 'facebook-ads' only
- Attribution Model: 'Last Click' only
- Prioritized Metrics: spend, revenue (order_revenue), ROAS, net profit (revenue - spend - cogs),
  total purchases (orders_quantity), new customer purchases (new_customer_orders),
  new customer revenue (new_customer_order_revenue), cost per purchase (spend / orders_quantity),
  and AOV (revenue / orders_quantity).
"""

import json
import subprocess
import sys
import urllib.request
from pathlib import Path

SHOP_ID = "eat-clean-bro-llc.myshopify.com"
SQL_URL = "https://api.triplewhale.com/api/v2/orcabase/api/sql"


def load_api_key() -> str:
    cred_dir = Path.home() / ".openclaw" / "credentials"
    key_path = cred_dir / "triplewhale-eat-clean-bro.key"
    rtf_path = cred_dir / "triplewhale-eat-clean-bro.rtf"
    if key_path.exists():
        raw = key_path.read_text().strip()
        if raw:
            return raw
    if rtf_path.exists():
        res = subprocess.run(
            ["textutil", "-convert", "txt", "-stdout", str(rtf_path)],
            capture_output=True,
            text=True,
            check=True,
        )
        raw = res.stdout.strip()
        key_path.write_text(raw + "\n")
        key_path.chmod(0o600)
        return raw
    raise FileNotFoundError(f"TripleWhale key not found in {cred_dir}")


def query_ecb_last_click(start_date: str, end_date: str) -> dict:
    api_key = load_api_key()
    query = """
    SELECT
        channel,
        SUM(spend) AS spend,
        SUM(orders_quantity) AS total_purchases,
        SUM(new_customer_orders) AS new_customer_purchases,
        SUM(order_revenue) AS revenue,
        SUM(new_customer_order_revenue) AS new_customer_revenue,
        SUM(cogs) AS cogs
    FROM pixel_joined_tvf
    WHERE event_date BETWEEN @startDate AND @endDate
      AND channel IN ('google-ads', 'facebook-ads')
      AND model = 'Last Click'
    GROUP BY channel
    """
    payload = {
        "shopId": SHOP_ID,
        "query": query,
        "period": {"startDate": start_date, "endDate": end_date},
    }
    req = urllib.request.Request(
        SQL_URL,
        data=json.dumps(payload).encode(),
        headers={
            "x-api-key": api_key,
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "OpenClaw-Reporter/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        rows = json.loads(resp.read().decode())

    out = {}
    for r in rows:
        ch = r.get("channel")
        spend = float(r.get("spend") or 0.0)
        purchases = float(r.get("total_purchases") or 0.0)
        nc_purchases = float(r.get("new_customer_purchases") or 0.0)
        rev = float(r.get("revenue") or 0.0)
        nc_rev = float(r.get("new_customer_revenue") or 0.0)
        cogs = float(r.get("cogs") or 0.0)
        profit = rev - spend - cogs
        roas = (rev / spend) if spend > 0 else 0.0
        cpp = (spend / purchases) if purchases > 0 else 0.0
        aov = (rev / purchases) if purchases > 0 else 0.0
        out[ch] = {
            "spend": round(spend, 2),
            "revenue": round(rev, 2),
            "roas": round(roas, 2),
            "net_profit": round(profit, 2),
            "cogs": round(cogs, 2),
            "total_purchases": int(round(purchases)),
            "new_customer_purchases": int(round(nc_purchases)),
            "new_customer_revenue": round(nc_rev, 2),
            "cost_per_purchase": round(cpp, 2),
            "aov": round(aov, 2),
        }
    return out


if __name__ == "__main__":
    if len(sys.argv) == 3:
        print(json.dumps(query_ecb_last_click(sys.argv[1], sys.argv[2]), indent=2))
    else:
        print("Usage: python3 pull_triplewhale_ecb.py YYYY-MM-DD YYYY-MM-DD")
