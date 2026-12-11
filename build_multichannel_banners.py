# -*- coding: utf-8 -*-
"""
build_multichannel_banners.py
Composites AI-generated Gemini artwork into pixel-perfect Multi-Channel Affiliate Banners:
- Hero Banner (2048 x 464) -> public/banner2/img.png
- 4 Sub-Banners (1240 x 428) -> public/banners/banner/1.png .. 4.png
- 4 Category Thumbnails (800 x 800) -> public/products/cat_*.png
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = r"C:\Users\Administrator\Desktop\mercy-web"
BRAIN_DIR = r"C:\Users\Administrator\.gemini\antigravity\brain\57ce271a-8b18-4734-a150-85cfabf71d72"

IMG_HERO_CLEAN = os.path.join(BRAIN_DIR, "affiliate_hub_banner_clean_1795154692112.jpg")
IMG_TIKTOK_TRENDS = os.path.join(BRAIN_DIR, "tiktok_shop_viral_trends_banner_1795154678016.jpg")
IMG_SHOPEE_SALE = os.path.join(BRAIN_DIR, "ps5_slim_shopee_sale_banner_1795099908610.jpg")
IMG_STREAM_STUDIO = os.path.join(BRAIN_DIR, "livestream_gaming_banner_1795099864193.jpg")
IMG_AFF_HUB_ALT = os.path.join(BRAIN_DIR, "affiliate_hub_banner_1795154671816.jpg")

FONT_PATH = r"C:\Windows\Fonts\arialbd.ttf"
FONT_REG = r"C:\Windows\Fonts\arial.ttf"

def get_font(size, bold=True):
    p = FONT_PATH if bold else FONT_REG
    try:
        return ImageFont.truetype(p, size)
    except:
        return ImageFont.load_default()

def draw_rounded_rect(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)

# ═══════════════════════════════════════════════════════════════
# 1. BUILD HERO BANNER: 2048 x 464 (img.png)
# ═══════════════════════════════════════════════════════════════
def build_hero_banner():
    target_w, target_h = 2048, 464
    out_path = os.path.join(BASE_DIR, "public", "banner2", "img.png")

    src = Image.open(IMG_HERO_CLEAN).convert("RGBA")

    # Fit cover
    scale = max(target_w / src.width, target_h / src.height)
    new_w = int(src.width * scale)
    new_h = int(src.height * scale)
    src_scaled = src.resize((new_w, new_h), Image.Resampling.LANCZOS)

    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    banner = src_scaled.crop((left, top, left + target_w, top + target_h))

    # Gradient overlay on the left to make typography crystal clear
    overlay = Image.new("RGBA", (target_w, target_h), (0, 0, 0, 0))
    d_overlay = ImageDraw.Draw(overlay)
    for x in range(1300):
        alpha = int(240 * ((1 - (x / 1300)) ** 1.3))
        d_overlay.line([(x, 0), (x, target_h)], fill=(12, 14, 24, alpha))

    banner = Image.alpha_composite(banner, overlay)
    draw = ImageDraw.Draw(banner)

    # 1. Pill Badge
    draw_rounded_rect(draw, (70, 36, 620, 72), radius=8, fill=(254, 44, 85, 240)) # TikTok Red/Neon
    draw.text((88, 43), "🔥 ĐẠI SÀN AFFILIATE ĐA KÊNH • TIKTOK SHOP × SHOPEE", font=get_font(15, bold=True), fill=(255, 255, 255))

    # 2. Headline
    draw.text((70, 86), "SĂN DEAL HOT & BÙNG NỔ HOA HỒNG", font=get_font(48, bold=True), fill=(255, 255, 255))

    # 3. Sub-headline
    draw.text((70, 150), "300+ SẢN PHẨM VIRAL • GIẢM TỚI 50% • FREESHIP EXTRA 0Đ", font=get_font(26, bold=True), fill=(37, 244, 238)) # Cyan
    draw.text((70, 190), "Trọn bộ Live Stream TikTok • PS5 Slim & GTA 6 • Gia Dụng & Công Nghệ Đời Sống", font=get_font(20, bold=False), fill=(225, 235, 245))

    # 4. Highlight Offer Tag
    draw_rounded_rect(draw, (70, 234, 760, 286), radius=10, fill=(238, 77, 45, 230), outline=(255, 255, 255), width=2)
    draw.text((88, 247), "⚡ ĐỒNG BỘ 100% LINK CHÍNH HÃNG • ĐƠN HÀNG & HOA HỒNG TỰ ĐỘNG", font=get_font(17, bold=True), fill=(255, 255, 255))

    # 5. Dual Action Buttons
    # Shopee Button
    draw_rounded_rect(draw, (70, 310, 350, 374), radius=12, fill=(238, 77, 45), outline=(255, 255, 255), width=2)
    draw.text((100, 328), "SĂN DEAL SHOPEE →", font=get_font(20, bold=True), fill=(255, 255, 255))

    # TikTok Shop Button
    draw_rounded_rect(draw, (370, 310, 670, 374), radius=12, fill=(20, 20, 25, 240), outline=(37, 244, 238), width=2)
    draw.text((395, 328), "🎵 TIKTOK SHOP DEALS →", font=get_font(20, bold=True), fill=(37, 244, 238))

    # Trust Badges
    draw.text((700, 322), "✓ 300+ Sản phẩm thật từ Shopee", font=get_font(16, bold=True), fill=(255, 255, 255))
    draw.text((700, 348), "✓ Tích hợp RioHub API hoa hồng chuẩn xác", font=get_font(16, bold=True), fill=(100, 240, 150))

    banner.save(out_path, "PNG")
    print("[HERO BANNER DONE]:", out_path)

# ═══════════════════════════════════════════════════════════════
# 2. BUILD SUB-BANNERS: 1240 x 428 (1.png, 2.png, 3.png, 4.png)
# ═══════════════════════════════════════════════════════════════
def build_sub_banner(src_path, out_name, badge_text, title, desc, cta_text, theme="cyan"):
    target_w, target_h = 1240, 428
    out_path = os.path.join(BASE_DIR, "public", "banners", "banner", out_name)

    src = Image.open(src_path).convert("RGBA")
    scale = max(target_w / src.width, target_h / src.height)
    new_w = int(src.width * scale)
    new_h = int(src.height * scale)
    src_scaled = src.resize((new_w, new_h), Image.Resampling.LANCZOS)

    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    banner = src_scaled.crop((left, top, left + target_w, top + target_h))

    overlay = Image.new("RGBA", (target_w, target_h), (0, 0, 0, 0))
    d_overlay = ImageDraw.Draw(overlay)

    for x in range(850):
        alpha = int(235 * ((1 - (x / 850)) ** 1.3))
        d_overlay.line([(x, 0), (x, target_h)], fill=(10, 14, 22, alpha))

    banner = Image.alpha_composite(banner, overlay)
    draw = ImageDraw.Draw(banner)

    # Accent color by theme
    if theme == "cyan":
        accent_color = (37, 244, 238)
        badge_bg = (254, 44, 85, 240)
    elif theme == "orange":
        accent_color = (255, 180, 0)
        badge_bg = (238, 77, 45, 240)
    elif theme == "purple":
        accent_color = (210, 130, 255)
        badge_bg = (138, 43, 226, 240)
    else:
        accent_color = (0, 220, 255)
        badge_bg = (0, 120, 255, 240)

    # Badge
    draw_rounded_rect(draw, (50, 40, 420, 72), radius=6, fill=badge_bg)
    draw.text((65, 46), badge_text, font=get_font(14, bold=True), fill=(255, 255, 255))

    # Title
    draw.text((50, 85), title, font=get_font(36, bold=True), fill=(255, 255, 255))

    # Description
    draw.text((50, 140), desc, font=get_font(18, bold=False), fill=(220, 230, 245))

    # Highlight tag
    draw_rounded_rect(draw, (50, 185, 520, 228), radius=8, fill=(255, 255, 255, 30), outline=accent_color, width=1)
    draw.text((65, 196), "🔥 TOP SẢN PHẨM BÁN CHẠY • VOUCHER CỰC SỐC", font=get_font(14, bold=True), fill=accent_color)

    # CTA Button
    draw_rounded_rect(draw, (50, 260, 290, 315), radius=10, fill=badge_bg[:3], outline=(255, 255, 255), width=2)
    draw.text((75, 275), cta_text, font=get_font(18, bold=True), fill=(255, 255, 255))

    banner.save(out_path, "PNG")
    print(f"[SUB-BANNER {out_name} DONE]:", out_path)

# ═══════════════════════════════════════════════════════════════
# 3. BUILD CATEGORY THUMBNAILS: 800 x 800
# ═══════════════════════════════════════════════════════════════
def build_category_thumbnails():
    cats = [
        ("cat_ps5.png", IMG_HERO_CLEAN, "MÁY PS5 & GAMING", "Sẵn sàng chiến GTA 6 4K 60FPS", (37, 244, 238)),
        ("cat_tiktok.png", IMG_TIKTOK_TRENDS, "TIKTOK TRENDING", "Sản phẩm video review triệu view", (254, 44, 85)),
        ("cat_shopee.png", IMG_SHOPEE_SALE, "SHOPEE SIÊU SALE", "Voucher giảm tới 50% & hoàn xu", (238, 77, 45)),
        ("cat_lifestyle.png", IMG_AFF_HUB_ALT, "GIA DỤNG & CÔNG NGHỆ", "Top Gia, chuột, phụ kiện thông minh", (100, 235, 120))
    ]

    for name, src_img, title, desc, color in cats:
        out_path = os.path.join(BASE_DIR, "public", "products", name)
        src = Image.open(src_img).convert("RGBA")
        
        # Center crop square
        dim = min(src.width, src.height)
        left = (src.width - dim) // 2
        top = (src.height - dim) // 2
        sq = src.crop((left, top, left + dim, top + dim)).resize((800, 800), Image.Resampling.LANCZOS)

        # Gradient overlay on bottom
        overlay = Image.new("RGBA", (800, 800), (0, 0, 0, 0))
        d_overlay = ImageDraw.Draw(overlay)
        for y in range(400, 800):
            alpha = int(240 * ((y - 400) / 400))
            d_overlay.line([(0, y), (800, y)], fill=(10, 12, 20, alpha))

        sq = Image.alpha_composite(sq, overlay)
        draw = ImageDraw.Draw(sq)

        # Title & desc
        draw_rounded_rect(draw, (40, 570, 280, 610), radius=6, fill=color)
        draw.text((55, 578), "HOT CATEGORY", font=get_font(15, bold=True), fill=(10, 10, 10))

        draw.text((40, 630), title, font=get_font(38, bold=True), fill=(255, 255, 255))
        draw.text((40, 685), desc, font=get_font(22, bold=False), fill=(220, 230, 240))

        sq.save(out_path, "PNG")
        print(f"[CATEGORY THUMB {name} DONE]:", out_path)

def main():
    print("=== ĐANG TẠO TOÀN BỘ BANNER ĐA KÊNH AFFILIATE CHO MERCY WEB ===")
    build_hero_banner()
    build_sub_banner(IMG_TIKTOK_TRENDS, "1.png", "🎵 TIKTOK SHOP VIRAL", "TIKTOK SHOP HOT DEALS", "300+ sản phẩm video review bán chạy toàn sàn", "XEM NGAY →", "cyan")
    build_sub_banner(IMG_SHOPEE_SALE, "2.png", "🔥 SHOPEE SUPER SALE", "SHOPEE SIÊU SALE HÀNG HIỆU", "Voucher trợ giá tới 50% & Freeship Extra 0Đ", "SĂN DEAL →", "orange")
    build_sub_banner(IMG_STREAM_STUDIO, "3.png", "🎮 GAMING & STREAM", "COMBO STREAM GTA 6 TIKTOK", "Bộ thiết bị PS5 Slim + Capture Card + Mic chuẩn", "XEM CẤU HÌNH →", "purple")
    build_sub_banner(IMG_AFF_HUB_ALT, "4.png", "⚡ ĐỜI SỐNG & TIỆN ÍCH", "GIA DỤNG & CÔNG NGHỆ HOT", "Top Gia, đồ gia dụng tiện ích & phụ kiện số", "KHÁM PHÁ →", "blue")
    build_category_thumbnails()
    print("=== HOÀN TẤT TẤT CẢ BANNER CHUẨN AFFILIATE ĐA KÊNH ===")

if __name__ == '__main__':
    main()
