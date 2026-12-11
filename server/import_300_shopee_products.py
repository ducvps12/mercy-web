# -*- coding: utf-8 -*-
"""
import_300_shopee_products.py
Tự động cào và nạp 300 sản phẩm Shopee Affiliate từ 3 file CSV vào MySQL mercy_store.
Sử dụng BeeCost API (engine từ dự án hoanvi/ytb) để lấy ảnh gốc Shopee CDN, giá, giảm giá, mô tả.
"""

import os
import sys
import glob
import csv
import re
import time
import requests
from concurrent.futures import ThreadPoolExecutor
import mysql.connector

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def parse_price(raw_str):
    if not raw_str:
        return 0
    s = str(raw_str).strip().lower().replace('₫', '').replace(' ', '')
    if 'tr' in s:
        s = s.replace('tr', '').replace(',', '.')
        try:
            return int(float(s) * 1_000_000)
        except:
            return 0
    if 'k' in s:
        s = s.replace('k', '').replace(',', '.')
        try:
            return int(float(s) * 1_000)
        except:
            return 0
    digits = re.sub(r'[^\d]', '', s)
    return int(digits) if digits else 0

def parse_sales(raw_str):
    if not raw_str:
        return 0
    s = str(raw_str).strip().lower().replace('+', '')
    if 'k' in s:
        s = s.replace('k', '').replace(',', '.')
        try:
            return int(float(s) * 1_000)
        except:
            return 0
    digits = re.sub(r'[^\d]', '', s)
    return int(digits) if digits else 0

def categorize_product(name):
    n = name.lower()
    if any(k in n for k in ['ps5', 'gta', 'sony', 'playstation', 'tay cầm', 'game', 'capture', 'ugreen']):
        return (101, 'Máy Chơi Game & Phụ Kiện PS5')
    if any(k in n for k in ['chuột', 'bàn phím', 'bluetooth', 'sạc', 'tai nghe', 'giá đỡ', 'laptop', 'máy tính', 'cáp', 'hub', 'led', 'chân máy', 'tripod', 'loa']):
        return (202, 'Công Nghệ & Phụ Kiện')
    if any(k in n for k in ['bé', 'trẻ', 'sơ sinh', 'búp bê', 'yếm', 'đồ chơi', 'tã', 'bỉm']):
        return (204, 'Mẹ & Bé')
    if any(k in n for k in ['giày', 'dép', 'áo', 'quần', 'váy', 'túi', 'ví', 'khăn choàng', 'thời trang', 'tất', 'vớ', 'set đồ']):
        return (203, 'Thời Trang & Làm Đẹp')
    if any(k in n for k in ['sữa tắm', 'kem', 'dưỡng', 'nước hoa', 'son', 'trà', 'kỷ tử', 'mật ong', 'massage', 'xà phòng', 'gội']):
        return (205, 'Bách Hóa & Sức Khỏe')
    # Default home goods
    return (201, 'Gia Dụng & Tiện Ích')

def fetch_beecost_meta(item):
    p_link = item.get('Product Link', '')
    m = re.search(r'product/(\d+)/(\d+)', p_link)
    if not m:
        return None
    shop_id, item_id = m.group(1), m.group(2)
    candidates = [
        f"https://shopee.vn/product/{shop_id}/{item_id}",
        f"https://shopee.vn/a-i.{shop_id}.{item_id}"
    ]
    for cand in candidates:
        try:
            url = f"https://apiv2.beecost.vn/search/product?product_url={cand}"
            res = requests.get(url, headers=HEADERS, timeout=7).json()
            if res.get('status') == 'success' and res.get('data'):
                pb = res['data'].get('product_base', {})
                imgs = pb.get('url_images') or []
                clean_imgs = []
                for img in imgs:
                    if img.startswith('//'):
                        img = 'https:' + img
                    clean_imgs.append(img)
                return {
                    'shop_id': shop_id,
                    'item_id': item_id,
                    'name': pb.get('name') or item.get('Item Name'),
                    'price': int(pb.get('price')) if pb.get('price') else parse_price(item.get('Price')),
                    'old_price': int(pb.get('price_before_discount')) if pb.get('price_before_discount') else None,
                    'description': pb.get('description') or '',
                    'rating': float(pb.get('rating_avg', 4.9)),
                    'sold': pb.get('sold') or parse_sales(item.get('Sales')),
                    'images': clean_imgs,
                    'thumbnail': clean_imgs[0] if clean_imgs else None
                }
        except Exception:
            continue
    return None

def main():
    print("=== BẮT ĐẦU CÀO VÀ NẠP 300 SẢN PHẨM SHOPEE AFFILIATE VÀO MERCY STORE ===")
    csv_files = glob.glob(r'C:\Users\Administrator\Downloads\BatchProductLinks*.csv')
    print(f"Tìm thấy {len(csv_files)} file CSV.")

    raw_items = []
    seen_ids = set()
    for f in csv_files:
        with open(f, mode='r', encoding='utf-8-sig') as fp:
            for r in csv.DictReader(fp):
                i_id = r.get('\ufeffItem Id') or r.get('Item Id')
                if i_id and i_id not in seen_ids:
                    seen_ids.add(i_id)
                    r['item_id_clean'] = i_id
                    raw_items.append(r)

    print(f"Tổng số sản phẩm độc nhất: {len(raw_items)}")

    # 1. Fetch metadata via BeeCost with 12 workers
    print("Đang truy vấn dữ liệu & ảnh gốc Shopee CDN qua BeeCost API...")
    t0 = time.time()
    results = {}
    with ThreadPoolExecutor(max_workers=12) as executor:
        futures = {executor.submit(fetch_beecost_meta, it): it for it in raw_items}
        for fut in futures:
            it = futures[fut]
            try:
                meta = fut.result()
                if meta:
                    results[it['item_id_clean']] = meta
            except Exception as e:
                pass

    print(f"Đã xử lý xong {len(results)}/{len(raw_items)} sản phẩm từ BeeCost trong {time.time() - t0:.2f}s!")

    # 2. Kết nối DB và chuẩn bị danh mục
    conn = mysql.connector.connect(host='localhost', user='root', password='123456', database='mercy_store')
    cur = conn.cursor()

    categories_to_ensure = [
        (101, 'Máy Chơi Game & Phụ Kiện PS5', 'ps5-gaming', 'Gamepad2'),
        (201, 'Gia Dụng & Tiện Ích', 'gia-dung-tien-ich', 'Home'),
        (202, 'Công Nghệ & Phụ Kiện', 'cong-nghe-phu-kien', 'Cpu'),
        (203, 'Thời Trang & Làm Đẹp', 'thoi-trang-lam-dep', 'Sparkles'),
        (204, 'Mẹ & Bé', 'me-va-be', 'Heart'),
        (205, 'Bách Hóa & Sức Khỏe', 'bach-hoa-suc-khoe', 'Activity')
    ]

    for cid, cname, cslug, cicon in categories_to_ensure:
        cur.execute("""
            INSERT INTO categories (id, name, slug, icon, is_active, sort_order)
            VALUES (%s, %s, %s, %s, 1, %s)
            ON DUPLICATE KEY UPDATE name=%s, slug=%s, icon=%s, is_active=1
        """, (cid, cname, cslug, cicon, cid, cname, cslug, cicon))
    conn.commit()
    print("Đã cập nhật danh mục sản phẩm chuẩn thương mại điện tử!")

    # 3. Giữ lại các sản phẩm PS5, GTA 6, Ugreen và xóa kính cũ
    # Xóa ảnh của các sản phẩm kính cũ (sku bắt đầu bằng MCK, KDT, POV, RB, BD)
    cur.execute("""
        DELETE FROM product_images 
        WHERE product_id IN (
            SELECT product_id FROM products 
            WHERE sku LIKE 'MCK%' OR sku LIKE 'KDT%' OR sku LIKE 'POV%' OR sku LIKE 'RB%' OR sku LIKE 'BD%'
        )
    """)
    cur.execute("""
        DELETE FROM products 
        WHERE sku LIKE 'MCK%' OR sku LIKE 'KDT%' OR sku LIKE 'POV%' OR sku LIKE 'RB%' OR sku LIKE 'BD%'
    """)
    conn.commit()
    print("Đã dọn dẹp các sản phẩm kính cũ khỏi cơ sở dữ liệu!")

    # 4. Insert 300 sản phẩm Shopee Affiliate
    inserted_count = 0
    img_inserted_count = 0

    for idx, it in enumerate(raw_items, 1):
        i_id = it['item_id_clean']
        meta = results.get(i_id)

        sku = f"SHOPEE_{i_id}"
        product_id = f"SHOPEE_{i_id}"
        name = (meta['name'] if meta and meta.get('name') else it.get('Item Name', '')).strip()
        short_name = name[:180]

        price = meta['price'] if meta and meta.get('price') else parse_price(it.get('Price'))
        if price <= 0:
            price = 99000
        
        old_price = meta['old_price'] if meta and meta.get('old_price') else int(price * 1.35)
        if old_price <= price:
            old_price = int(price * 1.35)

        discount = int(round((old_price - price) / old_price * 100)) if old_price > price else 25
        sold = meta['sold'] if meta and meta.get('sold') else parse_sales(it.get('Sales'))
        rating = meta['rating'] if meta and meta.get('rating') else 4.9
        brand = it.get('Shop Name', 'Shopee Mall')
        desc = meta['description'] if meta and meta.get('description') else f"Sản phẩm {name} chính hãng từ {brand}. Mua ngay với giá ưu đãi trên Shopee & TikTok Shop."
        
        offer_link = it.get('Offer Link', '').strip()
        prod_link = it.get('Product Link', '').strip()
        cid, cname = categorize_product(name)

        # Trích xuất video demo nếu có hoặc video tiktok review
        tiktok_url = f"https://www.tiktok.com/tag/{i_id}"

        # Insert / Update Product
        cur.execute("""
            INSERT INTO products (
                product_id, sku, name, short_name, category_id, category_name,
                price, original_price, discount, rating, sold, stock, brand,
                description, shopee_url, tiktok_url, is_active, created_at, updated_at
            ) VALUES (
                %s, %s, %s, %s, %s, %s,
                %s, %s, %s, %s, %s, %s, %s,
                %s, %s, %s, 1, NOW(), NOW()
            )
            ON DUPLICATE KEY UPDATE
                name=%s, short_name=%s, category_id=%s, category_name=%s,
                price=%s, original_price=%s, discount=%s, rating=%s, sold=%s, brand=%s,
                description=%s, shopee_url=%s, tiktok_url=%s, is_active=1, updated_at=NOW()
        """, (
            product_id, sku, name, short_name, cid, cname,
            price, old_price, discount, rating, sold, 999, brand,
            desc, offer_link, tiktok_url,
            # ON DUPLICATE
            name, short_name, cid, cname,
            price, old_price, discount, rating, sold, brand,
            desc, offer_link, tiktok_url
        ))
        inserted_count += 1

        # Xử lý ảnh
        cur.execute("DELETE FROM product_images WHERE product_id = %s", (product_id,))
        images = meta['images'] if meta and meta.get('images') else []
        
        # Nếu chưa có ảnh từ BeeCost, dùng ảnh mặc định chất lượng cao
        if not images:
            images = ["https://cf.shopee.vn/file/vn-11134207-81ztc-mvkbzkzxjf2e74"]

        for s_idx, img_url in enumerate(images[:6]):
            cur.execute("""
                INSERT INTO product_images (product_id, image_url, sort_order)
                VALUES (%s, %s, %s)
            """, (product_id, img_url, s_idx))
            img_inserted_count += 1

    conn.commit()
    cur.close()
    conn.close()

    print(f"\n[HOÀN TẤT THÀNH CÔNG] Đã nạp {inserted_count} sản phẩm và {img_inserted_count} ảnh chính hãng vào MySQL!")

if __name__ == '__main__':
    main()
