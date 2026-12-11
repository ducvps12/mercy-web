import { useRef, useMemo, useState, useEffect, useCallback } from "react";
import { ChevronLeft, ChevronRight, Play, Video, ExternalLink, ShoppingBag } from "lucide-react";
import { useShop } from "@/context/ShopContext";
import { formatPrice } from "@/data/products";
import { Link } from "react-router-dom";
import { API_BASE } from "@/lib/api";

export interface ReviewVideo {
  id: number;
  videoId?: string;
  youtubeId?: string;
  title: string;
  productIndex: number;
  thumbnail: string;
}

export const defaultReviews: ReviewVideo[] = [
  {
    id: 1,
    youtubeId: "x_Xo3iv8sio",
    title: "REVIEW CHIẾN GAME GTA 6 TRÊN PS5 SLIM CỰC MƯỢT",
    productIndex: 0,
    thumbnail: "https://cf.shopee.vn/file/vn-11134207-81ztc-mvkbzkzxjf2e74",
  },
  {
    id: 2,
    youtubeId: "V6hK54mS_r0",
    title: "UNBOXING THÙNG KHĂN GIẤY TOP GIA ĐA SẮC SIÊU DAI",
    productIndex: 3,
    thumbnail: "https://cf.shopee.vn/file/vn-11134207-81ztc-mvkbzkzxjf2e74",
  },
  {
    id: 3,
    youtubeId: "8Z0Z5k_9m2w",
    title: "SET HỘP QUÀ TẶNG CỐC CAO CẤP BÁN CHẠY TIKTOK",
    productIndex: 5,
    thumbnail: "https://cf.shopee.vn/file/vn-11134207-81ztc-mvkbzkzxjf2e74",
  },
  {
    id: 4,
    youtubeId: "581jK_m0E2w",
    title: "TEST CHUỘT KHÔNG DÂY BLUETOOTH TĨNH ÂM GIÁ RẺ",
    productIndex: 4,
    thumbnail: "https://cf.shopee.vn/file/vn-11134207-81ztc-mvkbzkzxjf2e74",
  },
  {
    id: 5,
    youtubeId: "6N3tY8W9r-g",
    title: "SET ĐỒ NỮ THU ĐÔNG FORM RỘNG TRENDING 2026",
    productIndex: 6,
    thumbnail: "https://cf.shopee.vn/file/vn-11134207-81ztc-mvkbzkzxjf2e74",
  },
  {
    id: 6,
    youtubeId: "7776ZqZ9jY8",
    title: "ĐÈN NGỦ DECOR CHẬU HOA ĐỔI MÀU TRIỆU VIEW",
    productIndex: 9,
    thumbnail: "https://cf.shopee.vn/file/vn-11134207-81ztc-mvkbzkzxjf2e74",
  }
];

const REVIEW_STORAGE_KEY = "mercy_review_videos_aff_v5";

export function getReviewVideos(): ReviewVideo[] {
  try {
    // Purge all legacy review keys
    localStorage.removeItem("mercy_review_videos");
    localStorage.removeItem("mercy_review_videos_v2");
    localStorage.removeItem("mercy_review_videos_v3");
    localStorage.removeItem("mercy_review_videos_aff_v4");

    const saved = localStorage.getItem(REVIEW_STORAGE_KEY);
    if (saved) {
      const parsed = JSON.parse(saved);
      if (Array.isArray(parsed) && parsed.length > 0 && !parsed.some(r => r?.title?.includes("KÍNH") || r?.title?.includes("Rayban") || r?.videoId === "7616957685631683861")) return parsed;
    }
  } catch {}
  return defaultReviews;
}

export function saveReviewVideos(reviews: ReviewVideo[]) {
  localStorage.setItem(REVIEW_STORAGE_KEY, JSON.stringify(reviews));
}

/**
 * Lazy-loaded TikTok video card.
 * The iframe is only mounted when the user taps/clicks the play button.
 * This prevents the TikTok SDK from firing hundreds of tracking requests
 * (batch/biz_id, item_list, translation_language, webmssdk …) on page load.
 */
const TikTokVideoCard = ({ item }: { item: any }) => {
  const [isPlaying, setIsPlaying] = useState(false);
  const [liveThumbnail, setLiveThumbnail] = useState<string | null>(() => {
    try { return localStorage.getItem(`tiktok_thumb_${item.videoId}`); } catch { return null; }
  });

  useEffect(() => {
    // Fetch the live thumbnail through our backend proxy (avoids CORS).
    // Falls back gracefully to product image if both fail.
    let cancelled = false;
    const fetchThumbnail = async () => {
      try {
        const res = await fetch(`${API_BASE}/tiktok/oembed/${item.videoId}`);
        if (!res.ok) return;
        const data = await res.json();
        if (!cancelled && data?.thumbnail_url) {
          setLiveThumbnail(data.thumbnail_url);
          try { localStorage.setItem(`tiktok_thumb_${item.videoId}`, data.thumbnail_url); } catch {}
        }
      } catch {
        // Silently fall back to cached/hardcoded/product image
      }
    };
    fetchThumbnail();
    return () => { cancelled = true; };
  }, [item.videoId]);

  return (
    <div
      key={item.id}
      className="snap-start flex-shrink-0 w-[280px] sm:w-[300px] md:w-[320px]"
    >
      {/* TikTok Video – loaded only on user interaction */}
      <div className="relative aspect-[9/16] bg-gray-900 rounded-xl mb-3 shadow-md border border-gray-100/50 overflow-hidden">
        {isPlaying ? (
          <div className="w-full h-full relative bg-black flex flex-col justify-between">
            {item.youtubeId ? (
              <iframe
                src={`https://www.youtube-nocookie.com/embed/${item.youtubeId}?autoplay=1&rel=0&modestbranding=1`}
                style={{ width: "100%", height: "100%", border: "none" }}
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen"
                allowFullScreen
                title={item.title}
              />
            ) : (
              <iframe
                src={`https://www.tiktok.com/player/v1/${item.videoId}?autoplay=1&music_info=0&description=0`}
                style={{ width: "100%", height: "100%", border: "none" }}
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen"
                allowFullScreen
                title={item.title}
              />
            )}

            {/* Floating High-Converting CTA bar over the active video */}
            <div className="absolute bottom-2 left-2 right-2 z-20 flex items-center justify-between p-2 rounded-xl bg-black/85 backdrop-blur-md border border-white/20 shadow-xl pointer-events-auto">
              <div className="min-w-0 pr-2">
                <p className="text-[11px] font-bold text-white truncate">{item.name}</p>
                <p className="text-xs font-black text-[#ffea00]">{formatPrice(item.price)}</p>
              </div>
              <a
                href={item.shopeeUrl || `/product/${item.productId}`}
                target="_blank"
                rel="noopener noreferrer"
                className="px-3 py-1.5 rounded-lg bg-gradient-to-r from-[#ee4d2d] to-[#ff5722] text-white text-[11px] font-bold whitespace-nowrap shadow-md hover:brightness-110 flex items-center gap-1 active:scale-95 transition-all"
              >
                <ShoppingBag className="w-3.5 h-3.5" />
                Mua ngay
                <ExternalLink className="w-3 h-3 ml-0.5" />
              </a>
            </div>
          </div>
        ) : (
          <button
            onClick={() => setIsPlaying(true)}
            className="w-full h-full relative flex flex-col items-center justify-center cursor-pointer group/play overflow-hidden"
            aria-label={`Phát video: ${item.title}`}
          >
            {/* Ambient blurred backdrop so frame is always full and rich */}
            <img
              src={item.image || "https://cf.shopee.vn/file/vn-11134207-81ztc-mvkbzkzxjf2e74"}
              alt={item.title}
              className="absolute inset-0 w-full h-full object-cover blur-md scale-110 opacity-40 brightness-75"
              loading="lazy"
            />
            {/* Crisp centered foreground product image */}
            <div className="absolute inset-0 flex items-center justify-center p-6 pb-20">
              <img
                src={item.image || "https://cf.shopee.vn/file/vn-11134207-81ztc-mvkbzkzxjf2e74"}
                alt={item.title}
                className="max-h-full max-w-full object-contain rounded-xl drop-shadow-2xl group-hover/play:scale-105 transition-transform duration-500"
                loading="lazy"
              />
            </div>
            {/* Dark gradient overlay for typography readability */}
            <div className="absolute inset-0 bg-gradient-to-t from-black/95 via-black/35 to-black/30 group-hover/play:from-black/90 transition-all pointer-events-none" />
            
            {/* Play button */}
            <div className="relative z-10 w-16 h-16 md:w-20 md:h-20 rounded-full bg-white/20 backdrop-blur-md border-2 border-white/40 flex items-center justify-center mb-3 group-hover/play:scale-110 group-hover/play:bg-[#fe2c55] group-hover/play:border-[#fe2c55] transition-all duration-300 shadow-2xl">
              <Play className="w-7 h-7 md:w-8 md:h-8 text-white ml-1" fill="white" />
            </div>
            <p className="relative z-10 text-white text-xs sm:text-sm font-bold px-4 text-center leading-snug drop-shadow-lg line-clamp-2">
              {item.title}
            </p>
            <p className="relative z-10 text-white/80 text-[11px] mt-2 flex items-center gap-1.5 font-medium bg-black/40 px-3 py-1 rounded-full border border-white/10 backdrop-blur-sm">
              <span className="w-2 h-2 rounded-full bg-[#25f4ee] animate-pulse" />
              Xem Video Review TikTok
            </p>
          </button>
        )}
      </div>

      {/* Product info */}
      <Link
        to={`/product/${item.productId}`}
        className="flex items-start gap-3 group/link bg-white border border-gray-100 p-3 rounded-xl hover:bg-red-50 hover:border-red-100 transition-all shadow-sm"
      >
        <img
          src={item.image}
          alt={item.name}
          loading="lazy"
          className="w-14 h-14 md:w-16 md:h-16 rounded-lg object-cover border border-gray-100 flex-shrink-0"
        />
        <div className="min-w-0">
          {item.originalPrice && (
            <div className="flex items-center gap-2 mb-0.5">
              <span className="text-xs text-gray-400 line-through">
                {formatPrice(item.originalPrice)}
              </span>
              <span className="text-xs text-red-600 font-semibold">
                -{Math.round(((item.originalPrice - item.price) / item.originalPrice) * 100)}%
              </span>
            </div>
          )}
          <p className="font-bold text-sm text-red-600">
            {formatPrice(item.price)}
          </p>
          <p className="text-xs text-gray-500 truncate group-hover/link:text-red-600 transition-colors">
            {item.name}
          </p>
        </div>
      </Link>
    </div>
  );
};

const ReviewSection = () => {
  const scrollRef = useRef<HTMLDivElement>(null);
  const { products } = useShop();

  const reviewItems = useMemo(() => {
    if (!products.length) return [];
    const reviews = getReviewVideos();
    return reviews.map((r) => {
      const p = products[r.productIndex] || products[0];
      return {
        ...r,
        name: p?.name || "Sản phẩm",
        price: p?.price || 0,
        originalPrice: p?.originalPrice,
        image: p?.image || "",
        productId: p?.id || "",
      };
    });
  }, [products]);

  // Don't render an empty white card when no reviews available
  if (reviewItems.length === 0) return null;

  const scroll = (dir: "left" | "right") => {
    if (!scrollRef.current) return;
    const amount = scrollRef.current.offsetWidth * 0.7;
    scrollRef.current.scrollBy({
      left: dir === "left" ? -amount : amount,
      behavior: "smooth",
    });
  };

  return (
    <section className="py-4 md:py-6">
      <div className="container mx-auto px-4">
        {/* FPT-style white card wrapper */}
        <div className="bg-white rounded-2xl shadow-sm p-4 md:p-6">
          <div className="flex items-center justify-between mb-5">
            <h2 className="text-lg md:text-xl font-bold text-gray-900 flex items-center gap-2">
              <Video className="w-5 h-5 md:w-6 md:h-6 text-red-600" />
              Góc review
            </h2>
            <span className="text-sm font-medium text-gray-500">
              Xem trực tiếp tại website
            </span>
          </div>

          <div className="relative group">
            <button
              onClick={() => scroll("left")}
              className="absolute -left-3 top-1/3 -translate-y-1/2 z-10 w-10 h-10 bg-white border border-gray-200 rounded-full flex items-center justify-center shadow-lg opacity-0 group-hover:opacity-100 transition-opacity hover:bg-gray-50"
            >
              <ChevronLeft className="w-5 h-5 text-gray-700" />
            </button>

            <div
              ref={scrollRef}
              className="flex gap-4 overflow-x-auto snap-x snap-mandatory pb-2"
              style={{ scrollbarWidth: "none", msOverflowStyle: "none" }}
            >
              {reviewItems.map((item) => (
                <TikTokVideoCard key={item.id} item={item} />
              ))}
            </div>

            <button
              onClick={() => scroll("right")}
              className="absolute -right-3 top-1/3 -translate-y-1/2 z-10 w-10 h-10 bg-white border border-gray-200 rounded-full flex items-center justify-center shadow-lg opacity-0 group-hover:opacity-100 transition-opacity hover:bg-gray-50"
            >
              <ChevronRight className="w-5 h-5 text-gray-700" />
            </button>
          </div>
        </div>
      </div>
    </section>
  );
};

export default ReviewSection;
