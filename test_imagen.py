import os
import requests

with open(r'c:\sunMy\trading_bot\.env', 'r', encoding='utf-8') as f:
    for line in f:
        if line.startswith('GEMINI_API_KEY='):
            key = line.strip().split('=', 1)[1].strip('"\'')
            break

print("Testing Gemini Key:", key[:8] + "..." + key[-4:])

# Test Imagen 3 / Imagen 3.0 via Gemini API
# endpoint: https://generativelanguage.googleapis.com/v1beta/models/imagen-3.0-generate-002:predict?key=...
url = f"https://generativelanguage.googleapis.com/v1beta/models/imagen-3.0-generate-002:predict?key={key}"
payload = {
    "instances": [
        {
            "prompt": "Cinematic Pinterest aesthetic photography, high-end 3D gaming studio with PS5 Slim, warm moody ambient lighting, luxury neon cyan and coral glows, aesthetic clean composition, 8k resolution, minimalist commercial product design, no text, no watermark"
        }
    ],
    "parameters": {
        "sampleCount": 1,
        "aspectRatio": "16:9"
    }
}

res = requests.post(url, json=payload)
print("Status:", res.status_code)
if res.status_code == 200:
    print("SUCCESS! Imagen 3 is available!")
else:
    print("Response:", res.text[:300])
