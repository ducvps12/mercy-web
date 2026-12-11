import requests

with open(r'c:\sunMy\trading_bot\.env', 'r', encoding='utf-8') as f:
    for line in f:
        if line.startswith('ETFBIT_API_KEY='):
            etf_key = line.strip().split('=', 1)[1].strip('"\'')
        if line.startswith('ETFBIT_BASE_URL='):
            etf_url = line.strip().split('=', 1)[1].strip('"\'')

headers = {
    "Authorization": f"Bearer {etf_key}",
    "Content-Type": "application/json"
}

# Test DALL-E 3 on ETFBit
res = requests.post(f"{etf_url}/images/generations", headers=headers, json={
    "model": "dall-e-3",
    "prompt": "Pinterest aesthetic hero banner visual background, dark luxury tech studio with PS5 and neon accents, clean minimal photography, no text, 8k",
    "n": 1,
    "size": "1792x1024"
})
print("ETFBit image gen status:", res.status_code)
if res.status_code == 200:
    print("SUCCESS! URL:", res.json().get('data', [{}])[0].get('url', ''))
else:
    print("Error:", res.text[:300])
