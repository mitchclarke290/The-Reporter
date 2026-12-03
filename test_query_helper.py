import subprocess, json

def query_ads(conditions, fields, resource):
    # build mcp query
    cmd = [
        "python3", "-c", f"""
import json, urllib.request, urllib.parse, os

# load token from adc
import google.auth
from google.auth.transport.requests import Request

creds, project = google.auth.default(scopes=['https://www.googleapis.com/auth/adwords'])
creds.refresh(Request())
token = creds.token
dev_token = os.environ['GOOGLE_ADS_DEVELOPER_TOKEN']

headers = {{
    'Authorization': f'Bearer {{token}}',
    'developer-token': dev_token,
    'login-customer-id': '5671434588',
    'Content-Type': 'application/json'
}}

query = \"\"\"SELECT {', '.join(fields)} FROM {resource} WHERE {' AND '.join(conditions)}\"\"\"
req = urllib.request.Request(
    'https://googleads.googleapis.com/v18/customers/2739592523/googleAds:search',
    data=json.dumps({{'query': query}}).encode(),
    headers=headers
)
with urllib.request.urlopen(req) as resp:
    print(resp.read().decode())
"""
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    try:
        return json.loads(res.stdout).get("results", [])
    except:
        return []

print("Running deep audit...")
