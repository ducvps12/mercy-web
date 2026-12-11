import requests

with open(r'c:\sunMy\trading_bot\.env', 'r', encoding='utf-8') as f:
    for line in f:
        if line.startswith('VYCE_API_KEY='):
            vyce_key = line.strip().split('=', 1)[1].strip('"\'')
        if line.startswith('VYCE_BASE_URL='):
            vyce_url = line.strip().split('=', 1)[1].strip('"\'')

print("Vyce URL:", vyce_url)
headers = {
    "Authorization": f"Bearer {vyce_key}",
    "Content-Type": "application/json"
}

# Check models available on Vyce
res = requests.get(f"{vyce_url}/models", headers=headers)
print("Models status:", res.status_code)
if res.status_code == 200:
    data = res.json()
    model_ids = [m['id'] for m in data.get('data', [])]
    img_models = [m for m in model_ids if any(x in m.lower() for x in ['dall', 'flux', 'image', 'sd', 'stable'])]
    print("Image models on Vyce:", img_models)
    print("Total models:", len(model_ids))
