import mysql.connector

conn = mysql.connector.connect(
    host='127.0.0.1',
    user='root',
    password='123456',
    database='mercy_store',
    charset='utf8mb4'
)
cur = conn.cursor()

# 1. Update or insert Categories
categories = [
    (101, 'Máy Chơi Game PS5', 'may-ps5', 'Gamepad2', 1),
    (102, 'Game GTA 6 & Đĩa Game', 'game-gta-6', 'Disc', 2),
    (103, 'Phụ Kiện Livestream & Gaming', 'phu-kien-stream', 'Video', 3)
]
for cat_id, name, slug, icon, sort_order in categories:
    cur.execute('''
        INSERT INTO categories (id, name, slug, icon, sort_order, is_active)
        VALUES (%s, %s, %s, %s, %s, 1)
        ON DUPLICATE KEY UPDATE name=VALUES(name), slug=VALUES(slug), icon=VALUES(icon), sort_order=VALUES(sort_order);
    ''', (cat_id, name, slug, icon, sort_order))

# 2. Main PS5 Product
ps5_desc = '''<p><strong>Máy chơi game Sony PlayStation 5 (PS5) Slim Model CFI-2118A01</strong> – Cỗ máy chuẩn mực để trải nghiệm siêu phẩm <strong>Grand Theft Auto VI (GTA 6)</strong> ngay trong ngày đầu phát hành.</p>
<p>Rockstar Games ưu tiên phát hành độc quyền trước trên hệ máy Console thế hệ mới. Với PS5 Slim, bạn được tận hưởng đồ họa 4K chân thực, công nghệ dò tia Ray-Tracing, SSD siêu tốc và phản hồi xúc giác Haptic Feedback đỉnh cao từ tay cầm DualSense.</p>
<h3>Đặc Điểm Nổi Bật:</h3>
<ul>
  <li><strong>Chiến mượt mà GTA 6:</strong> Hỗ trợ độ phân giải 4K 60FPS mượt mà, công nghệ Ray-tracing tái hiện Vice City sống động như thật.</li>
  <li><strong>SSD tốc độ 5.5 GB/s:</strong> Tải map thế giới mở khổng lồ trong tích tắc, không gián đoạn cảm xúc.</li>
  <li><strong>Tay cầm DualSense không dây:</strong> Cò thích ứng Adaptive Triggers và rung phản hồi Haptic Feedback cảm nhận từng cú đạp ga, bắn súng và va chạm.</li>
  <li><strong>Bảo hành uy tín:</strong> Bảo hành điện tử chính hãng Sony Việt Nam hoặc bảo hành trực tiếp từ đại lý Gameshop Trọng Lễ (9 năm uy tín).</li>
</ul>'''

features_vn = '["Hỗ trợ chơi GTA 6 độ phân giải 4K 60FPS", "SSD siêu tốc 5.5 GB/s không độ trễ", "Công nghệ Ray-Tracing dò tia thời gian thực", "Âm thanh 3D Tempest Audio sống động", "Tay cầm DualSense phản hồi xúc giác chân thực", "Nguồn AC 110V-220V Auto-volt tiện dụng"]'

cur.execute('''
    INSERT INTO products (
        product_id, sku, name, short_name, category_id, category_name, price, original_price, discount,
        badge, rating, sold, stock, brand, description, shopee_url, tiktok_url, is_flash_sale, flash_sale_percent,
        is_active, features_vn, warranty_data
    ) VALUES (
        %s, %s, %s, %s, %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
        %s, %s, %s
    ) ON DUPLICATE KEY UPDATE
        name=VALUES(name), short_name=VALUES(short_name), category_id=VALUES(category_id), category_name=VALUES(category_name),
        price=VALUES(price), original_price=VALUES(original_price), discount=VALUES(discount), badge=VALUES(badge),
        rating=VALUES(rating), sold=VALUES(sold), stock=VALUES(stock), brand=VALUES(brand), description=VALUES(description),
        shopee_url=VALUES(shopee_url), is_flash_sale=VALUES(is_flash_sale), features_vn=VALUES(features_vn), warranty_data=VALUES(warranty_data);
''', (
    'PS5-SLIM-CFI-2118A01', 'PS5-SLIM-VN',
    'Máy Chơi Game Sony PlayStation 5 (PS5) Slim Chính Hãng [CFI-2118A01] - Sẵn Sàng Chiến GTA 6',
    'PlayStation 5 Slim (CFI-2118A01)',
    101, 'Máy Chơi Game PS5', 20990000, 22990000, 9,
    'HOT SALE GTA 6', 5.0, 438, 25, 'Sony PlayStation', ps5_desc,
    'https://s.shopee.vn/5AuAoyJRQU', 'https://www.tiktok.com', 1, 9,
    1, features_vn, 'Bảo hành chính hãng Sony Việt Nam theo SĐT hoặc bảo hành Shop 3 - 12 tháng với bản Standard / Digital'
))

# 3. Product images
cur.execute('DELETE FROM product_images WHERE product_id=%s', ('PS5-SLIM-CFI-2118A01',))
cur.executemany('''
    INSERT INTO product_images (product_id, image_url, sort_order) VALUES (%s, %s, %s)
''', [
    ('PS5-SLIM-CFI-2118A01', '/products/ps5_slim_main.png', 0),
    ('PS5-SLIM-CFI-2118A01', '/products/ps5_shopee_product.jpg', 1)
])

# 4. Product variants
cur.execute('DELETE FROM product_variants WHERE product_id=%s', ('PS5-SLIM-CFI-2118A01',))
cur.executemany('''
    INSERT INTO product_variants (product_id, variant_name, is_active) VALUES (%s, %s, %s)
''', [
    ('PS5-SLIM-CFI-2118A01', 'Slim ổ đĩa CH', 1),
    ('PS5-SLIM-CFI-2118A01', 'Slim standard 2 tay', 1)
])

# 5. Product specs
specs = [
    ('CPU', 'AMD Zen 2 (8 nhân 16 luồng, xung nhịp 3.5GHz)'),
    ('GPU', 'Kiến trúc RDNA 2 AMD, sức mạnh 10.28 TFLOPS, tốc độ 2.23GHz, hỗ trợ Ray-tracing'),
    ('Bộ nhớ RAM', '16GB GDDR6 băng thông 448 GB/s'),
    ('Bộ nhớ lưu trữ SSD', '825GB / 1TB SSD tốc độ đọc 5.5 GB/s (load map GTA 6 tức thì)'),
    ('Ổ đĩa quang', 'BD/DVD 4K Ultra HD Blu-ray'),
    ('Nguồn điện', 'AC 110V - 220V (Auto-volt toàn cầu)'),
    ('Cổng kết nối', 'HDMI 2.1 (hỗ trợ 4K 120Hz, 8K), Wi-Fi 6, Bluetooth 5.1, USB-C SuperSpeed'),
    ('Model PlayStation', 'CFI-2118A01'),
    ('Phụ kiện kèm máy', '1 tay cầm DualSense Wireless, cáp nguồn, cáp HDMI, chân đế đứng, sách hướng dẫn'),
    ('Bảo hành', 'Bảo hành điện tử chính hãng Sony VN hoặc bảo hành đại lý Gameshop Trọng Lễ 3-12 tháng')
]
cur.execute('DELETE FROM product_specs WHERE product_id=%s', ('PS5-SLIM-CFI-2118A01',))
for idx, (spec_name, spec_val) in enumerate(specs):
    cur.execute('''
        INSERT INTO product_specs (product_id, spec_name, spec_value, sort_order)
        VALUES (%s, %s, %s, %s)
    ''', ('PS5-SLIM-CFI-2118A01', spec_name, spec_val, idx))

# 6. Add GTA 6 Game and Capture card products
cur.execute('''
    INSERT INTO products (
        product_id, sku, name, short_name, category_id, category_name, price, original_price, discount,
        badge, rating, sold, stock, brand, description, shopee_url, is_flash_sale, is_active
    ) VALUES (
        %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
    ) ON DUPLICATE KEY UPDATE name=VALUES(name), price=VALUES(price), shopee_url=VALUES(shopee_url);
''', (
    'GTA6-PS5-PREORDER', 'GAME-GTA6',
    'Đĩa Game Grand Theft Auto VI (GTA 6) PlayStation 5 Standard Edition - Đặt Trước Có Quà',
    'GTA 6 PS5 Standard Edition',
    102, 'Game GTA 6 & Đĩa Game', 2190000, 2390000, 8,
    'PRE-ORDER HOT', 5.0, 120, 50, 'Rockstar Games',
    '<p>Siêu phẩm được mong đợi nhất thập kỷ từ Rockstar Games đưa người chơi trở lại Vice City trong thế giới mở rực rỡ và sống động bậc nhất lịch sử gaming.</p>',
    'https://s.shopee.vn/5AuAoyJRQU', 1, 1
))
cur.execute('DELETE FROM product_images WHERE product_id=%s', ('GTA6-PS5-PREORDER',))
cur.execute('INSERT INTO product_images (product_id, image_url, sort_order) VALUES (%s, %s, %s)',
    ('GTA6-PS5-PREORDER', '/products/gta6_cover.jpg', 0))

# 7. Add Capture Card
cur.execute('''
    INSERT INTO products (
        product_id, sku, name, short_name, category_id, category_name, price, original_price, discount,
        badge, rating, sold, stock, brand, description, shopee_url, is_flash_sale, is_active
    ) VALUES (
        %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
    ) ON DUPLICATE KEY UPDATE name=VALUES(name), price=VALUES(price), shopee_url=VALUES(shopee_url);
''', (
    'CAPTURE-UGREEN-25773', 'STREAM-CAP-01',
    'Thiết Bị Thu Hình Livestream Capture Card UGREEN 25773 4K Loop Out - 1080p 60fps Cho PS5',
    'Capture Card UGREEN 25773',
    103, 'Phụ Kiện Livestream & Gaming', 650000, 850000, 23,
    'TIẾT KIỆM TIKTOK', 4.9, 310, 80, 'UGREEN',
    '<p>Capture card có cổng HDMI Loop Out vừa xuất hình mượt mà lên màn hình TV vừa truyền trực tiếp về máy tính/laptop để phát sóng TikTok LIVE Studio chuẩn 1080p 60FPS.</p>',
    'https://s.shopee.vn/5AuAoyJRQU', 0, 1
))
cur.execute('DELETE FROM product_images WHERE product_id=%s', ('CAPTURE-UGREEN-25773',))
cur.execute('INSERT INTO product_images (product_id, image_url, sort_order) VALUES (%s, %s, %s)',
    ('CAPTURE-UGREEN-25773', '/products/ps5_slim_main.png', 0))

conn.commit()
conn.close()
print('SUCCESSFULLY_SEEDED_PS5_GTA6')
