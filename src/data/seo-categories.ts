import { Gamepad2, Disc, Video, Glasses as GlassesIcon, Camera, Languages, Bot, Package } from "lucide-react";

export interface CategorySEO {
  title: string;
  slug: string;
  description: string;
  metaDescription: string;
  shortDesc: string;
  url: string;
  icon: any;
  /** Solid Tailwind background utility, e.g. "bg-red-50" */
  iconBg: string;
  /** Solid Tailwind text utility, e.g. "text-red-600" */
  iconColor: string;
  /** @deprecated kept for backward compatibility, prefer iconBg + iconColor */
  gradient: string;
  /** @deprecated kept for backward compatibility */
  lightBg: string;
  image: string;
  keywords: string;
}

export const categorySEO: Record<string, CategorySEO> = {
  "Máy Chơi Game PS5": {
    title: "Máy Chơi Game PS5",
    slug: "may-ps5",
    description: "Máy chơi game Sony PlayStation 5 (PS5) Slim chính hãng giá tốt nhất. Chuẩn bị cỗ máy chiến mượt mà siêu phẩm GTA 6 độ phân giải 4K 60FPS.",
    metaDescription: "Mua máy PS5 Slim chính hãng bảo hành Sony VN. Giá tốt nhất, sẵn sàng chiến GTA 6 đỉnh cao đồ họa 4K Ray-tracing.",
    shortDesc: "Chiến mượt mà GTA 6 4K 60FPS Ray-Tracing",
    url: "/danh-muc/may-ps5",
    icon: Gamepad2,
    iconBg: "bg-blue-50",
    iconColor: "text-blue-600",
    gradient: "from-blue-600 via-indigo-600 to-sky-600",
    lightBg: "from-blue-50 via-indigo-50 to-sky-50",
    image: "/products/ps5_slim_main.png",
    keywords: "ps5, ps5 slim, mua ps5, playstation 5, gta 6 ps5, may choi game ps5",
  },
  "Game GTA 6 & Đĩa Game": {
    title: "Game GTA 6 & Đĩa Game PS5",
    slug: "game-gta-6",
    description: "Đĩa game Grand Theft Auto VI (GTA 6) cho PlayStation 5 bản Standard và Collector's Edition. Đặt trước để nhận quà tặng độc quyền ngày ra mắt.",
    metaDescription: "Đặt trước đĩa game GTA 6 PS5 chính hãng Rockstar Games. Trải nghiệm Vice City thế giới mở chân thực.",
    shortDesc: "Siêu phẩm thế giới mở thế hệ mới Rockstar Games",
    url: "/danh-muc/game-gta-6",
    icon: Disc,
    iconBg: "bg-amber-50",
    iconColor: "text-amber-600",
    gradient: "from-amber-500 via-orange-500 to-rose-500",
    lightBg: "from-amber-50 via-orange-50 to-rose-50",
    image: "/products/gta6_cover.jpg",
    keywords: "gta 6, dia game gta 6, pre order gta 6, grand theft auto vi, gta 6 ps5",
  },
  "Phụ Kiện Livestream & Gaming": {
    title: "Phụ Kiện Livestream & Gaming",
    slug: "phu-kien-stream",
    description: "Thiết bị thu hình Capture Card UGREEN 4K Loop Out, mic thu âm, tai nghe gaming, tay cầm DualSense phụ phục vụ livestream TikTok và chiến game.",
    metaDescription: "Trọn bộ phụ kiện livestream GTA 6 TikTok: Capture Card 4K, tay cầm phụ DualSense, mic thu âm giá học sinh sinh viên.",
    shortDesc: "Capture Card 4K, Mic, Tay cầm DualSense chiến game & stream",
    url: "/danh-muc/phu-kien-stream",
    icon: Video,
    iconBg: "bg-purple-50",
    iconColor: "text-purple-600",
    gradient: "from-purple-500 via-pink-500 to-red-500",
    lightBg: "from-purple-50 via-pink-50 to-red-50",
    image: "/products/ps5_slim_main.png",
    keywords: "capture card ps5, stream gta 6 tiktok, ugreen 25773, phu kien gaming, tay cam ps5",
  },
  "Kính Thông Minh AI": {
    title: "Kính Thông Minh AI",
    slug: "kinh-thong-minh-ai",
    description: "Kính thông minh đa chức năng tích hợp AI: nghe nhạc bluetooth, gọi điện rảnh tay, trợ lý AI thông minh, chống nắng UV400.",
    metaDescription: "Mua kính thông minh AI chính hãng tại Mercy. Nghe nhạc bluetooth, gọi điện rảnh tay, trợ lý AI.",
    shortDesc: "Nghe nhạc, gọi điện, trợ lý AI thông minh",
    url: "/danh-muc/kinh-thong-minh-ai",
    icon: GlassesIcon,
    iconBg: "bg-red-50",
    iconColor: "text-red-600",
    gradient: "from-red-500 via-rose-500 to-pink-500",
    lightBg: "from-red-50 via-rose-50 to-pink-50",
    image: "/products/MCK5.0D-0.jpg",
    keywords: "kính thông minh, kính AI, kính bluetooth, smart glasses",
  },
  "Kính Có Camera": {
    title: "Kính Camera POV",
    slug: "kinh-camera",
    description: "Kính có camera quay phim POV chất lượng 2K, chụp ảnh 32MP sắc nét.",
    metaDescription: "Mua kính có camera POV 2K chính hãng tại Mercy.",
    shortDesc: "Quay POV 2K, chụp ảnh 32MP sắc nét",
    url: "/danh-muc/kinh-camera",
    icon: Camera,
    iconBg: "bg-slate-50",
    iconColor: "text-slate-700",
    gradient: "from-blue-500 via-indigo-500 to-violet-500",
    lightBg: "from-blue-50 via-indigo-50 to-violet-50",
    image: "/products/POV5.0D-0.jpg",
    keywords: "kính camera, kính quay phim, kính POV",
  },
};

// Get all categories as array
export const allCategories = Object.entries(categorySEO).map(([key, val]) => ({
  categoryName: key,
  ...val,
}));

// Find category by slug
export function getCategoryBySlug(slug: string): (CategorySEO & { categoryName: string }) | null {
  const entry = Object.entries(categorySEO).find(([, v]) => v.slug === slug);
  if (!entry) return null;
  return { categoryName: entry[0], ...entry[1] };
}

// All category slugs (for sitemap/routes)
export const categorySlugs = Object.values(categorySEO).map(c => c.slug);
