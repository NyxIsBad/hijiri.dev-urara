import ipaddress
import json
import os
import re
import sys
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def fail(message):
    print(message, file=sys.stderr)
    raise SystemExit(1)


try:
    with urlopen('https://api.ipify.org', timeout=10) as response:
        public_ip = str(ipaddress.IPv4Address(response.read().decode().strip()))
except Exception:
    fail('unable to detect public ip')

zone_id = os.environ.get('CLOUDFLARE_ZONE_ID', '')
token = os.environ.get('CLOUDFLARE_API_TOKEN', '')
if not re.fullmatch(r'[0-9a-f]{32}', zone_id) or not token:
    fail('cloudflare api fail')

base_url = f'https://api.cloudflare.com/client/v4/zones/{zone_id}/dns_records'
headers = {
    'Authorization': f'Bearer {token}',
    'Accept': 'application/json',
}
query = urlencode({'type': 'A', 'name': 'hijiri.dev', 'per_page': 100})

try:
    with urlopen(Request(f'{base_url}?{query}', headers=headers), timeout=10) as response:
        listing = json.load(response)
except Exception:
    fail('cloudflare api fail')

if listing.get('success') is not True:
    fail('cloudflare api fail')

records = listing.get('result')
if not isinstance(records, list) or len(records) != 1:
    fail('unexpected dns record')

record = records[0]
if (
    record.get('type') != 'A'
    or record.get('name') != 'hijiri.dev'
    or record.get('proxied') is not False
    or not re.fullmatch(r'[0-9a-f]{32}', str(record.get('id', '')))
):
    fail('unexpected dns record')

try:
    existing_ip = str(ipaddress.IPv4Address(record.get('content', '')))
except Exception:
    fail('unexpected dns record')

if existing_ip == public_ip:
    raise SystemExit(0)

body = json.dumps({'content': public_ip}).encode()
update = Request(
    f"{base_url}/{record['id']}",
    data=body,
    headers={**headers, 'Content-Type': 'application/json'},
    method='PATCH',
)

try:
    with urlopen(update, timeout=10) as response:
        result = json.load(response)
except Exception:
    fail('cloudflare api fail')

if result.get('success') is not True:
    fail('cloudflare api fail')

updated = result.get('result')
if not isinstance(updated, dict) or updated.get('content') != public_ip:
    fail('unexpected dns record')
