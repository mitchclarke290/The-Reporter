import subprocess
from pathlib import Path

p = Path("drafts/michelle-monthly-2026-11.md")
text = p.read_text()

old_block = """**Meta:**

* Meta Ads metrics for November 1–30 are currently unavailable because the Meta Graph API access token expired on November 29, 2026. Once the token is refreshed, Meta performance bullets will be added.

**Optimizations & Suggestions:**

* On Google, we are maintaining lean winter bidding focused on indoor aquarium visits and holiday gift card / 2-for-1 promotional searches at sub-$0.60 CPC.
* On Meta, refresh the expired `META_ACCESS_TOKEN` so we can pull full November holiday event and gift card performance and optimize December spend."""

new_block = """**Meta:**

* In the Jenkinson's Boardwalk Meta account, November scaled aggressively into holiday promotions and winter events: media investment more than doubled (+106.5%) from $1,667.64 in October to $3,443.08 in November, driving 76 tracked online `Purchase` conversions (up from 0 in October), 175 complete registrations, 224 add-to-carts, and 1,754 event RSVPs (+142.6% vs. 723 in October) across 308,699 impressions (+21.9%) and 13,819 clicks (4.48% CTR, $0.25 CPC).
* Holiday sale campaigns delivered strong direct-response conversion volume: `AS | Jenkinson's | Meta | Holiday Sale Live - Purchases` generated 68 purchases at a $20.40 cost per purchase alongside 23 registrations and 208 add-to-carts on $1,387.38 in spend (4.01% CTR), while `AS | Jenkinson's | Meta | Holiday VIP - Copy` produced 8 purchases ($12.45 CPP) and 152 VIP registrations ($0.66 cost per registration) at an elite 8.71% CTR on $99.58 in spend.
* Seasonal family event and evergreen campaigns sustained massive regional engagement: `Event: Seas & Greetings` ($302.54 spend, 687 RSVPs), `Event: Photos with Santa on the Amusement Park Train` ($99.05 spend, 634 RSVPs, 7.29% CTR), and `Event: Noon Years Eve` ($147.75 spend, 433 RSVPs) combined for 1,754 RSVPs, while `AS | JBW | LPV | Open All Year | 2026-27` drove 3,921 landing page views and 6,749 clicks on $1,406.78 in spend.

**Optimizations & Suggestions:**

* On Google, we are maintaining lean winter bidding focused on indoor aquarium visits and holiday gift card / 2-for-1 promotional searches at sub-$0.60 CPC.
* Recommend scaling budget behind `AS | Jenkinson's | Meta | Holiday Sale Live - Purchases` ($20.40 CPP) and `Holiday VIP` ($12.45 CPP, 8.71% CTR) through December holiday shopping deadlines, while refreshing retargeting creative toward the 224 add-to-carts and 175 registrations to close late-season gift card and ticket buyers."""

assert old_block in text, "old_block not found!"
p.write_text(text.replace(old_block, new_block))

out = subprocess.run([
    "gog", "docs", "write", "1J-x2-olJGTWjilJMdezk62vuO7lZb1bwiMInQAzh58s",
    "--account", "mitchell@adaptingsocial.com", "--markdown", "--replace",
    "--file", "drafts/michelle-monthly-2026-11.md", "--no-input", "-y"
], capture_output=True, text=True, check=True)
print(out.stdout)
