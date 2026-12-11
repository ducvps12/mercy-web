with open(r'c:\sunMy\trading_bot\.env', 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith('#'): continue
        if '=' in line:
            k, v = line.split('=', 1)
            if any(term in k.upper() for term in ['VYCE', 'OPENAI', 'FAL', 'REPLICATE', 'MIDJOURNEY', 'STABILITY', 'XPL', 'ETFBIT']):
                print(f"{k} = {v[:10]}... (len {len(v)})")
