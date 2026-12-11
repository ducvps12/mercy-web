import os
from PIL import Image

BRAIN_DIR = r"C:\Users\Administrator\.gemini\antigravity\brain\57ce271a-8b18-4734-a150-85cfabf71d72"
HERO_SRC = os.path.join(BRAIN_DIR, "affiliate_hub_banner_clean_1795154692112.jpg")
TIKTOK_SRC = os.path.join(BRAIN_DIR, "tiktok_shop_viral_trends_banner_1795154678016.jpg")
SHOPEE_SRC = os.path.join(BRAIN_DIR, "ps5_slim_shopee_sale_banner_1795099908610.jpg")

OUT_HERO = r"C:\Users\Administrator\Desktop\mercy-web\public\banner2\img.png"
OUT_P1 = r"C:\Users\Administrator\Desktop\mercy-web\public\banners\banner\1.png"
OUT_P2 = r"C:\Users\Administrator\Desktop\mercy-web\public\banners\banner\2.png"

def fit_cover(src_path, out_path, target_size):
    im = Image.open(src_path)
    tw, th = target_size
    scale = max(tw / im.width, th / im.height)
    nw, nh = int(im.width * scale), int(im.height * scale)
    im_scaled = im.resize((nw, nh), Image.Resampling.LANCZOS)
    left = (nw - tw) // 2
    top = (nh - th) // 2
    cropped = im_scaled.crop((left, top, left + tw, top + th))
    cropped.save(out_path, quality=95)
    print("Saved clean AI banner to:", out_path)

# Hero: 2048 x 540 (clean widescreen AI artwork, NO text stamping)
fit_cover(HERO_SRC, OUT_HERO, (2048, 540))

# Promo 1: 1200 x 480 (clean TikTok viral AI artwork)
fit_cover(TIKTOK_SRC, OUT_P1, (1200, 480))

# Promo 2: 1200 x 480 (clean Shopee sale AI artwork)
fit_cover(SHOPEE_SRC, OUT_P2, (1200, 480))
