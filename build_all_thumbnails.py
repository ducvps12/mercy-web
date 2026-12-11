import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE_DIR = r"C:\Users\Administrator\Desktop\mercy-web"
BRAIN_DIR = r"C:\Users\Administrator\.gemini\antigravity\brain\57ce271a-8b18-4734-a150-85cfabf71d72"

IMG_HERO_SRC = os.path.join(BRAIN_DIR, "ps5_slim_gta6_banner_1795099726790.jpg")
IMG_GTA6_SRC = os.path.join(BRAIN_DIR, "gta6_vice_city_banner_1795099855976.jpg")
IMG_STREAM_SRC = os.path.join(BRAIN_DIR, "livestream_gaming_banner_1795099864193.jpg")
IMG_SHOPEE_SRC = os.path.join(BRAIN_DIR, "ps5_slim_shopee_sale_banner_1795099908610.jpg")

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
    
    # Load base image
    src = Image.open(IMG_HERO_SRC).convert("RGBA")
    
    # Scale to cover target height with overflow
    scale = target_h / src.height
    new_w = int(src.width * scale)
    new_h = target_h
    if new_w < target_w:
        scale = target_w / src.width
        new_w = target_w
        new_h = int(src.height * scale)
    
    src_scaled = src.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    # Crop right-aligned to showcase the PS5 console and Vice City neon lights
    left = new_w - target_w
    top = (new_h - target_h) // 2
    banner = src_scaled.crop((left, top, left + target_w, top + target_h))
    
    # Create gradient overlay on the left for crisp typography
    overlay = Image.new("RGBA", (target_w, target_h), (0, 0, 0, 0))
    d_overlay = ImageDraw.Draw(overlay)
    
    for x in range(1200):
        # Quadratic fade from dark solid to transparent
        alpha = int(235 * ((1 - (x / 1200)) ** 1.3))
        d_overlay.line([(x, 0), (x, target_h)], fill=(12, 16, 28, alpha))
        
    banner = Image.alpha_composite(banner, overlay)
    draw = ImageDraw.Draw(banner)
    
    # Draw badges and texts
    # Badge 1: Official Store
    draw_rounded_rect(draw, (80, 48, 520, 84), radius=8, fill=(238, 77, 45, 240)) # Shopee Orange
    draw.text((95, 54), "CHÍNH HÃNG SONY VN • GIAN HÀNG 9 NĂM UY TÍN", font=get_font(16, bold=True), fill=(255, 255, 255))
    
    # Main Headline
    draw.text((80, 102), "SẴN SÀNG CHIẾN SIÊU PHẨM GTA 6", font=get_font(52, bold=True), fill=(255, 255, 255))
    
    # Sub-headline with gradient/cyan accent
    draw.text((80, 172), "MÁY PLAYSTATION 5 SLIM [CFI-2118A01] CHÍNH HÃNG", font=get_font(28, bold=True), fill=(0, 230, 255))
    draw.text((80, 214), "Đồ họa 4K 60FPS • Ray-Tracing Dò Tia • SSD Tốc Độ 5.5 GB/s Tải Map Tức Thì", font=get_font(21, bold=False), fill=(220, 230, 245))
    
    # Golden Voucher Highlight Box
    draw_rounded_rect(draw, (80, 260, 680, 316), radius=10, fill=(255, 215, 0, 230), outline=(255, 255, 255), width=2)
    draw.text((98, 274), "🔥 VOUCHER GIẢM 2.000.000Đ TRÊN SHOPEE (GAMESHOP TRỌNG LỄ)", font=get_font(18, bold=True), fill=(20, 20, 20))
    
    # CTA Button
    draw_rounded_rect(draw, (80, 342, 380, 408), radius=12, fill=(238, 77, 45), outline=(255, 255, 255), width=2)
    draw.text((115, 360), "MUA NGAY TRÊN SHOPEE →", font=get_font(22, bold=True), fill=(255, 255, 255))
    
    # Delivery & Warranty tags
    draw.text((410, 355), "✓ Giao hàng hỏa tốc toàn quốc", font=get_font(17, bold=True), fill=(255, 255, 255))
    draw.text((410, 382), "✓ Bảo hành điện tử Sony VN kích hoạt qua SĐT", font=get_font(17, bold=True), fill=(100, 235, 120))
    
    banner.save(out_path, "PNG")
    print("Created Hero Banner:", out_path, banner.size)

# ═══════════════════════════════════════════════════════════════
# 2. BUILD SUB-BANNERS: 1240 x 428 (1.png, 2.png, 3.png, 4.png)
# ═══════════════════════════════════════════════════════════════
def build_sub_banner(src_path, out_name, badge_text, title, desc, cta_text, theme="cyan"):
    target_w, target_h = 1240, 428
    out_path = os.path.join(BASE_DIR, "public", "banners", "banner", out_name)
    
    src = Image.open(src_path).convert("RGBA")
    
    scale = target_h / src.height
    new_w = int(src.width * scale)
    new_h = target_h
    if new_w < target_w:
        scale = target_w / src.width
        new_w = target_w
        new_h = int(src.height * scale)
        
    src_scaled = src.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    banner = src_scaled.crop((left, top, left + target_w, top + target_h))
    
    # Left gradient overlay
    overlay = Image.new("RGBA", (target_w, target_h), (0, 0, 0, 0))
    d_overlay = ImageDraw.Draw(overlay)
    for x in range(850):
        alpha = int(230 * ((1 - (x / 850)) ** 1.3))
        d_overlay.line([(x, 0), (x, target_h)], fill=(10, 14, 25, alpha))
        
    banner = Image.alpha_composite(banner, overlay)
    draw = ImageDraw.Draw(banner)
    
    # Badge
    badge_bg = (238, 77, 45) if theme == "orange" else ((220, 38, 38) if theme == "red" else (14, 116, 144))
    draw_rounded_rect(draw, (45, 42, 380, 74), radius=6, fill=badge_bg)
    draw.text((58, 48), badge_text, font=get_font(14, bold=True), fill=(255, 255, 255))
    
    # Title
    draw.text((45, 92), title, font=get_font(38, bold=True), fill=(255, 255, 255))
    
    # Description
    draw.text((45, 150), desc[0], font=get_font(20, bold=True), fill=(0, 230, 255) if theme != "orange" else (255, 215, 0))
    draw.text((45, 185), desc[1], font=get_font(18, bold=False), fill=(225, 235, 245))
    
    # CTA button
    btn_color = (238, 77, 45) if theme == "orange" else (37, 99, 235)
    draw_rounded_rect(draw, (45, 240, 290, 295), radius=10, fill=btn_color, outline=(255, 255, 255), width=2)
    draw.text((68, 254), cta_text, font=get_font(18, bold=True), fill=(255, 255, 255))
    
    banner.save(out_path, "PNG")
    print("Created Sub Banner:", out_path, banner.size)

# ═══════════════════════════════════════════════════════════════
# 3. BUILD CATEGORY THUMBNAILS: 800 x 800 (cat_*.png)
# ═══════════════════════════════════════════════════════════════
def build_category_thumbnail(src_path, out_name, zoom=1.0):
    target_w, target_h = 800, 800
    out_path = os.path.join(BASE_DIR, "public", "products", out_name)
    
    src = Image.open(src_path).convert("RGBA")
    
    # Scale to cover 800x800
    scale = max(target_w / src.width, target_h / src.height) * zoom
    new_w = int(src.width * scale)
    new_h = int(src.height * scale)
    
    src_scaled = src.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    thumb = src_scaled.crop((left, top, left + target_w, top + target_h))
    
    thumb.save(out_path, "PNG")
    print("Created Category Thumbnail:", out_path, thumb.size)

# Run all builds
build_hero_banner()

build_sub_banner(
    IMG_GTA6_SRC, "1.png",
    "PRE-ORDER ĐĨA GAME PS5",
    "GRAND THEFT AUTO VI",
    ["Siêu phẩm thế giới mở đỉnh cao thế hệ mới", "Trở lại Vice City • Đặt trước nhận ngay quà tặng độc quyền"],
    "ĐẶT TRƯỚC NGAY →", theme="cyan"
)

build_sub_banner(
    IMG_STREAM_SRC, "2.png",
    "BỘ LIVESTREAM GAMING TIKTOK",
    "STREAM GTA 6 TIKTOK 4K",
    ["Capture Card UGREEN 4K Loop Out + Mic Fifine", "Kết nối mượt mà từ PS5 sang PC/Laptop không độ trễ"],
    "XEM TRỌN BỘ →", theme="purple"
)

build_sub_banner(
    IMG_SHOPEE_SRC, "3.png",
    "FLASH SALE ĐỘC QUYỀN SHOPEE",
    "VOUCHER GIẢM 2.000.000Đ",
    ["Gameshop Trọng Lễ • 9 năm uy tín • 8.4k Đánh giá 5.0⭐", "Bảo hành Sony VN điện tử • Áp voucher Xtra tiết kiệm tối đa"],
    "LẤY VOUCHER NGAY →", theme="orange"
)

build_sub_banner(
    IMG_HERO_SRC, "4.png",
    "HỆ MÁY ĐỘC QUYỀN NGÀY RA MẮT",
    "PLAYSTATION 5 SLIM",
    ["GTA 6 phát hành trước trên Console, PC trễ 1-2 năm", "Sở hữu ngay cỗ máy chiến game chuẩn mực nhất 2026"],
    "MUA PS5 NGAY →", theme="red"
)

# Build 4 square category cards
build_category_thumbnail(IMG_HERO_SRC, "cat_ps5.png", zoom=1.1)
build_category_thumbnail(IMG_GTA6_SRC, "cat_gta6.png", zoom=1.1)
build_category_thumbnail(IMG_STREAM_SRC, "cat_stream.png", zoom=1.1)
build_category_thumbnail(IMG_SHOPEE_SRC, "cat_flashsale.png", zoom=1.1)

print("ALL_BANNERS_BUILT_SUCCESSFULLY")
