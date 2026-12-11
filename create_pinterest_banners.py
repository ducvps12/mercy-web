# -*- coding: utf-8 -*-
"""
create_pinterest_banners.py (V5 - Pure Alpha Compositing & Safe Fonts)
Guarantees:
- Zero white blob artifacts (all translucent shapes use proper alpha composite layers).
- Zero square box [] font errors (no unmapped unicode emojis in Arial/Segoe).
- Clean Pinterest editorial aesthetics with rich layered composition.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

OUTPUT_HERO = r"C:\Users\Administrator\Desktop\mercy-web\public\banner2\img.png"
OUTPUT_PROMO_1 = r"C:\Users\Administrator\Desktop\mercy-web\public\banners\banner\1.png"
OUTPUT_PROMO_2 = r"C:\Users\Administrator\Desktop\mercy-web\public\banners\banner\2.png"

# Product images to composite
PS5_IMG_PATH = r"C:\Users\Administrator\Desktop\mercy-web\public\products\cat_ps5.png"
TIKTOK_IMG_PATH = r"C:\Users\Administrator\Desktop\mercy-web\public\products\cat_tiktok.png"
SHOPEE_IMG_PATH = r"C:\Users\Administrator\Desktop\mercy-web\public\products\cat_shopee.png"

def get_font(size, bold=False):
    font_names = [
        "C:\\Windows\\Fonts\\segoeuib.ttf" if bold else "C:\\Windows\\Fonts\\segoeui.ttf",
        "C:\\Windows\\Fonts\\arialbd.ttf" if bold else "C:\\Windows\\Fonts\\arial.ttf",
        "C:\\Windows\\Fonts\\tahomabd.ttf" if bold else "C:\\Windows\\Fonts\\tahoma.ttf",
    ]
    for fn in font_names:
        if os.path.exists(fn):
            try:
                return ImageFont.truetype(fn, size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_rounded_card(img_path, size, radius=24, border_color=(255, 255, 255, 60), border_width=2):
    """Loads an image, fits into rounded rectangle with border and dark background"""
    card = Image.new("RGBA", size, (24, 25, 32, 255))
    if os.path.exists(img_path):
        try:
            prod = Image.open(img_path).convert("RGBA")
            prod.thumbnail((size[0] - 28, size[1] - 28), Image.Resampling.LANCZOS)
            offset_x = (size[0] - prod.width) // 2
            offset_y = (size[1] - prod.height) // 2
            card.paste(prod, (offset_x, offset_y), prod)
        except Exception as e:
            print("Error loading prod:", e)
    
    # Mask rounded corners
    mask = Image.new("L", size, 0)
    draw_mask = ImageDraw.Draw(mask)
    draw_mask.rounded_rectangle([(0, 0), (size[0]-1, size[1]-1)], radius=radius, fill=255)
    card.putalpha(mask)
    
    # Border
    bordered = Image.new("RGBA", size, (0, 0, 0, 0))
    bordered.paste(card, (0, 0), card)
    draw_b = ImageDraw.Draw(bordered)
    draw_b.rounded_rectangle([(1, 1), (size[0]-2, size[1]-2)], radius=radius, outline=border_color, width=border_width)
    return bordered

def generate_hero():
    w, h = 1920, 600
    canvas = Image.new("RGBA", (w, h), (14, 15, 20, 255))
    
    # 1. Ambient lighting glow
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw_glow = ImageDraw.Draw(glow)
    draw_glow.ellipse([(1100, -100), (1900, 700)], fill=(254, 44, 85, 40)) # TikTok coral
    draw_glow.ellipse([(1400, 100), (2100, 800)], fill=(37, 244, 238, 25))  # Cyan
    draw_glow.ellipse([(-200, 200), (500, 900)], fill=(238, 77, 45, 25))   # Shopee orange
    glow = glow.filter(ImageFilter.GaussianBlur(130))
    canvas = Image.alpha_composite(canvas, glow)
    
    # 2. Right Side: Floating Pinterest Pin Cards
    card1 = draw_rounded_card(PS5_IMG_PATH, (380, 440), radius=28, border_color=(255, 255, 255, 80))
    card2 = draw_rounded_card(TIKTOK_IMG_PATH, (280, 320), radius=24, border_color=(254, 44, 85, 120))
    card3 = draw_rounded_card(SHOPEE_IMG_PATH, (260, 300), radius=22, border_color=(238, 77, 45, 120))
    
    canvas.paste(card2, (1080, 60), card2)
    canvas.paste(card3, (1560, 200), card3)
    canvas.paste(card1, (1260, 110), card1)
    
    # 3. Translucent Shapes Layer (using alpha composite so no solid white artifacts!)
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw_ov = ImageDraw.Draw(overlay)
    
    font_tag = get_font(18, bold=True)
    font_h1 = get_font(50, bold=True)
    font_h2 = get_font(32, bold=True)
    font_desc = get_font(21, bold=False)
    font_badge = get_font(17, bold=True)
    font_btn = get_font(22, bold=True)
    font_pin = get_font(15, bold=True)
    
    # Tag Pill on Hero
    tag_text = "PINTEREST CURATED • TIKTOK SHOP × SHOPEE 2026"
    tag_bbox = font_tag.getbbox(tag_text)
    tag_w = tag_bbox[2] - tag_bbox[0] + 36
    draw_ov.rounded_rectangle([(100, 65), (100 + tag_w, 105)], radius=20, fill=(255, 255, 255, 30), outline=(255, 255, 255, 70), width=1)
    
    # Feature Badges
    badges = ["300+ Deal Bán Chạy", "Voucher Tới -50%", "Freeship Toàn Quốc", "Đã Kiểm Duyệt 100%"]
    bx = 100
    by = 350
    for b in badges:
        bb = font_badge.getbbox(b)
        bw = bb[2] - bb[0] + 28
        draw_ov.rounded_rectangle([(bx, by), (bx + bw, by + 36)], radius=18, fill=(38, 42, 54, 230), outline=(255, 255, 255, 45), width=1)
        bx += bw + 14
        
    # Dual CTA Buttons
    # Button 1: Solid Crimson
    btn1_text = "Săn Deal Hot Ngay →"
    b1_w = font_btn.getbbox(btn1_text)[2] - font_btn.getbbox(btn1_text)[0] + 48
    draw_ov.rounded_rectangle([(100, 420), (100 + b1_w, 480)], radius=30, fill=(230, 0, 35, 255))
    
    # Button 2: Glassmorphic outline
    btn2_text = "Xem Feed Video TikTok →"
    b2_w = font_btn.getbbox(btn2_text)[2] - font_btn.getbbox(btn2_text)[0] + 48
    b2_x = 100 + b1_w + 18
    draw_ov.rounded_rectangle([(b2_x, 420), (b2_x + b2_w, 480)], radius=30, fill=(255, 255, 255, 25), outline=(255, 255, 255, 80), width=2)
    
    # Floating pin tags on cards
    draw_ov.rounded_rectangle([(1280, 500), (1550, 538)], radius=19, fill=(12, 14, 18, 230), outline=(255, 255, 255, 80), width=1)
    draw_ov.rounded_rectangle([(1090, 75), (1310, 112)], radius=18, fill=(254, 44, 85, 235))
    draw_ov.rounded_rectangle([(1570, 215), (1800, 252)], radius=18, fill=(238, 77, 45, 235))
    
    # Merge overlay with alpha
    canvas = Image.alpha_composite(canvas, overlay)
    
    # 4. Text Layer
    draw = ImageDraw.Draw(canvas)
    
    # Tag text
    draw.text((118, 74), tag_text, font=font_tag, fill=(255, 255, 255, 245))
    
    # Main Title
    draw.text((100, 130), "SĂN DEAL VIRAL & THỊNH HÀNH", font=font_h1, fill=(255, 255, 255, 255))
    draw.text((100, 195), "KHÁM PHÁ 300+ SẢN PHẨM TRIỆU VIEW", font=font_h2, fill=(255, 75, 105, 255))
    
    # Subtitle
    draw.text((100, 258), "Trọn bộ Gaming PS5 Slim • Đồ Gia Dụng Tiện Ích • Phụ Kiện Stream & Thời Trang", font=font_desc, fill=(210, 215, 225, 255))
    draw.text((100, 292), "Đồng bộ giá tốt nhất từ Shopee Affiliate & TikTok Shop • Freeship Extra 0đ", font=font_desc, fill=(160, 168, 182, 255))
    
    # Badge texts
    bx = 100
    for b in badges:
        bb = font_badge.getbbox(b)
        bw = bb[2] - bb[0] + 28
        draw.text((bx + 14, by + 8), b, font=font_badge, fill=(240, 245, 255, 255))
        bx += bw + 14
        
    # Button texts
    draw.text((124, 436), btn1_text, font=font_btn, fill=(255, 255, 255, 255))
    draw.text((b2_x + 24, 436), btn2_text, font=font_btn, fill=(255, 255, 255, 255))
    
    # Pin tag texts
    draw.text((1296, 508), "PS5 SLIM • 20.990.000đ", font=font_pin, fill=(255, 255, 255, 255))
    draw.text((1106, 83), "TIKTOK VIRAL #1", font=font_pin, fill=(255, 255, 255, 255))
    draw.text((1586, 223), "SHOPEE SIÊU SALE", font=font_pin, fill=(255, 255, 255, 255))
    
    # Final save with clean RGB conversion
    rgb_canvas = Image.new("RGB", (w, h), (14, 15, 20))
    rgb_canvas.paste(canvas, (0, 0), canvas)
    rgb_canvas.save(OUTPUT_HERO, quality=95)
    print("Generated Clean Hero:", OUTPUT_HERO)

def generate_promo(filename, title, subtitle, tag, color_accent, img_path):
    w, h = 960, 360
    canvas = Image.new("RGBA", (w, h), (16, 17, 24, 255))
    
    # Glow
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw_glow = ImageDraw.Draw(glow)
    draw_glow.ellipse([(550, -50), (1050, 400)], fill=(*color_accent[:3], 45))
    glow = glow.filter(ImageFilter.GaussianBlur(80))
    canvas = Image.alpha_composite(canvas, glow)
    
    # Right side card
    card = draw_rounded_card(img_path, (260, 290), radius=22, border_color=(255, 255, 255, 60))
    canvas.paste(card, (640, 35), card)
    
    # Overlay layer for translucent pill
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw_ov = ImageDraw.Draw(overlay)
    
    font_tag = get_font(15, bold=True)
    font_h1 = get_font(32, bold=True)
    font_desc = get_font(17, bold=False)
    font_btn = get_font(18, bold=True)
    
    tag_w = font_tag.getbbox(tag)[2] - font_tag.getbbox(tag)[0] + 28
    draw_ov.rounded_rectangle([(45, 35), (45 + tag_w, 68)], radius=16, fill=(255, 255, 255, 28), outline=(255, 255, 255, 65), width=1)
    
    btn_text = "Khám Phá Ngay →"
    btn_w = font_btn.getbbox(btn_text)[2] - font_btn.getbbox(btn_text)[0] + 36
    draw_ov.rounded_rectangle([(45, 230), (45 + btn_w, 275)], radius=22, fill=color_accent)
    
    canvas = Image.alpha_composite(canvas, overlay)
    
    # Draw texts
    draw = ImageDraw.Draw(canvas)
    draw.text((59, 42), tag, font=font_tag, fill=(255, 255, 255, 245))
    draw.text((45, 90), title, font=font_h1, fill=(255, 255, 255, 255))
    draw.text((45, 145), subtitle, font=font_desc, fill=(190, 195, 210, 255))
    draw.text((45, 175), "Đồng bộ giỏ hàng • Trực tiếp từ nhà bán uy tín", font=font_desc, fill=(150, 155, 170, 255))
    draw.text((63, 241), btn_text, font=font_btn, fill=(255, 255, 255, 255))
    
    rgb_canvas = Image.new("RGB", (w, h), (16, 17, 24))
    rgb_canvas.paste(canvas, (0, 0), canvas)
    rgb_canvas.save(filename, quality=95)
    print("Generated Clean Promo:", filename)

if __name__ == "__main__":
    generate_hero()
    generate_promo(
        OUTPUT_PROMO_1,
        "TIKTOK SHOP VIRAL DEALS",
        "Top video review triệu view & sản phẩm hot trend",
        "TIKTOK SHOP TRENDING 2026",
        (254, 44, 85, 255),
        TIKTOK_IMG_PATH
    )
    generate_promo(
        OUTPUT_PROMO_2,
        "SHOPEE SIÊU SALE HÀNG HIỆU",
        "Giảm tới 50% & Voucher Freeship Extra 0Đ",
        "SHOPEE SIÊU HỘI MUA SẮM",
        (238, 77, 45, 255),
        SHOPEE_IMG_PATH
    )
