import { useState, useMemo } from "react";
import { formatPrice } from "@/data/products";
import { useNavigate } from "react-router-dom";
import { useShop } from "@/context/ShopContext";
import { Play, Sparkles, ExternalLink, ShoppingBag, Eye, X, Volume2, Flame } from "lucide-react";

const categoryTabs = [
  { label: "🔥 Tất cả (300+ SP)", value: "all" },
  { label: "🎵 TikTok Hot Trending", value: "tiktok_hot" },
  { label: "🎮 PS5 & GTA 6", value: "Máy Chơi Game & Phụ Kiện PS5" },
  { label: "⚡ Công Nghệ & Gaming", value: "Công Nghệ & Phụ Kiện" },
  { label: "🏡 Gia Dụng & Tiện Ích", value: "Gia Dụng & Tiện Ích" },
  { label: "👗 Thời Trang & Phụ Kiện", value: "Thời Trang & Làm Đẹp" },
  { label: "🍼 Mẹ & Bé", value: "Mẹ & Bé" },
  { label: "🌿 Bách Hóa & Sức Khỏe", value: "Bách Hóa & Sức Khỏe" },
];

const CategorySuggestions = () => {
  const navigate = useNavigate();
  const { products } = useShop();
  const [activeTab, setActiveTab] = useState("all");
  const [visibleCount, setVisibleCount] = useState(18);
  const [activeVideoModal, setActiveVideoModal] = useState<any | null>(null);

  // Filter products based on active tab
  const filteredProducts = useMemo(() => {
    if (!products || products.length === 0) return [];
    
    if (activeTab === "all") {
      return products;
    }
    if (activeTab === "tiktok_hot") {
      // Products with high sales or high discount
      return [...products].sort((a, b) => (b.sold || 0) - (a.sold || 0));
    }
    return products.filter((p) => p.category === activeTab);
  }, [activeTab, products]);

  const displayProducts = useMemo(() => {
    return filteredProducts.slice(0, visibleCount);
  }, [filteredProducts, visibleCount]);

  const handleOpenShopee = (e: React.MouseEvent, url?: string) => {
    e.stopPropagation();
    if (url) {
      window.open(url, "_blank", "noopener,noreferrer");
    }
  };

  const handleOpenTikTok = (e: React.MouseEvent, product: any) => {
    e.stopPropagation();
    setActiveVideoModal(product);
  };

  if (products.length === 0) {
    return (
      <section className="py-6">
        <div className="container">
          <div className="bg-white rounded-3xl shadow-sm p-6">
            <div className="h-6 w-48 bg-gray-200 rounded animate-pulse mb-6" />
            <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-6 gap-4">
              {Array.from({ length: 12 }).map((_, i) => (
                <div key={i} className="aspect-[9/16] bg-gray-100 rounded-2xl animate-pulse" />
              ))}
            </div>
          </div>
        </div>
      </section>
    );
  }

  return (
    <section className="py-6 md:py-8">
      <div className="container">
        {/* TikTok & Shopee Showcase Container */}
        <div className="bg-gradient-to-b from-[#121214] via-[#18181b] to-[#121214] rounded-3xl p-4 md:p-7 shadow-xl border border-gray-800 text-white">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-6">
            <div>
              <div className="flex items-center gap-2 mb-1.5">
                <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-bold bg-gradient-to-r from-[#fe2c55] via-[#ff0050] to-[#25f4ee] text-white shadow-sm">
                  <Flame className="w-3.5 h-3.5 animate-bounce" />
                  TIKTOK SHOP & SHOPEE AFFILIATE FEED
                </span>
                <span className="text-xs text-gray-400 font-medium hidden sm:inline">
                  • 300+ Sản Phẩm Hoa Hồng Cao Đã Đồng Bộ
                </span>
              </div>
              <h2 className="text-xl md:text-2xl font-black text-white flex items-center gap-2">
                Video Sản Phẩm Bán Chạy & Gợi Ý Thịnh Hành
              </h2>
            </div>

            <div className="flex items-center gap-2 text-xs text-gray-300">
              <span className="flex items-center gap-1 bg-white/10 px-3 py-1.5 rounded-full backdrop-blur-sm border border-white/10">
                <span className="w-2 h-2 rounded-full bg-emerald-400 animate-ping" />
                Live Affiliate Link 2026
              </span>
            </div>
          </div>

          {/* Category Tabs */}
          <div className="flex gap-2 mb-6 overflow-x-auto pb-2 scrollbar-none">
            {categoryTabs.map((tab) => {
              const isActive = activeTab === tab.value;
              return (
                <button
                  key={tab.value}
                  onClick={() => {
                    setActiveTab(tab.value);
                    setVisibleCount(18);
                  }}
                  className={`px-4 py-2 rounded-full text-xs font-bold whitespace-nowrap transition-all duration-300 border flex items-center gap-1.5 ${
                    isActive
                      ? "bg-gradient-to-r from-[#fe2c55] to-[#ff0050] text-white border-transparent shadow-lg shadow-red-500/20 scale-105"
                      : "bg-white/5 text-gray-300 border-white/10 hover:bg-white/10 hover:border-white/20"
                  }`}
                >
                  {tab.label}
                </button>
              );
            })}
          </div>

          {/* Product Cards Grid - 9:16 TikTok Vertical Video Format */}
          <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-6 gap-3 md:gap-4">
            {displayProducts.map((product) => {
              const discount = product.discount || (
                product.originalPrice && product.originalPrice > product.price
                  ? Math.round(((product.originalPrice - product.price) / product.originalPrice) * 100)
                  : 0
              );

              return (
                <div
                  key={product.id}
                  onClick={() => navigate(`/product/${product.id}`)}
                  className="group relative bg-[#1f1f23] rounded-2xl overflow-hidden border border-white/10 hover:border-[#fe2c55] transition-all duration-300 hover:shadow-2xl hover:shadow-[#fe2c55]/20 flex flex-col cursor-pointer"
                >
                  {/* Media Reel Frame - 9:15 Aspect Ratio (TikTok / Reels format) */}
                  <div className="relative aspect-[9/15] w-full overflow-hidden bg-[#121214] flex items-center justify-center">
                    {/* Atmospheric Blurred Backdrop — ensures frame is rich and immersive */}
                    <img
                      src={product.image || "https://cf.shopee.vn/file/vn-11134207-81ztc-mvkbzkzxjf2e74"}
                      alt={product.name}
                      className="absolute inset-0 w-full h-full object-cover blur-md scale-115 opacity-35 brightness-75 pointer-events-none"
                      loading="lazy"
                    />

                    {/* Crisp Centered Product Image — 100% visible, perfectly framed without awkward cropping */}
                    <div className="absolute inset-0 flex items-center justify-center p-3 pb-16 z-0">
                      <img
                        src={product.image || "https://cf.shopee.vn/file/vn-11134207-81ztc-mvkbzkzxjf2e74"}
                        alt={product.name}
                        className="max-h-full max-w-full object-contain drop-shadow-2xl group-hover:scale-108 transition-transform duration-500 ease-out"
                        loading="lazy"
                      />
                    </div>

                    {/* Gradient Overlay for Video Contrast */}
                    <div className="absolute inset-0 bg-gradient-to-t from-black/95 via-black/25 to-black/50 pointer-events-none z-10" />

                    {/* Top Badges — guaranteed on EVERY card */}
                    <div className="absolute top-2 left-2 right-2 flex items-center justify-between gap-1 pointer-events-none z-20">
                      <span className="flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-bold bg-black/75 backdrop-blur-md text-white border border-white/20 shadow-sm">
                        <span className="w-1.5 h-1.5 rounded-full bg-[#25f4ee] animate-pulse" />
                        TikTok
                      </span>
                      {discount > 0 ? (
                        <span className="px-1.5 py-0.5 rounded bg-gradient-to-r from-[#ff0050] to-[#ee1d52] text-white font-extrabold text-[10px] shadow-sm">
                          -{discount}%
                        </span>
                      ) : (
                        <span className="px-1.5 py-0.5 rounded bg-gradient-to-r from-amber-500 to-orange-500 text-white font-extrabold text-[10px] shadow-sm">
                          FREESHIP
                        </span>
                      )}
                    </div>

                    {/* Centered Pulsing Play Button */}
                    <div 
                      onClick={(e) => handleOpenTikTok(e, product)}
                      className="absolute inset-0 flex items-center justify-center opacity-85 group-hover:opacity-100 transition-opacity z-20"
                    >
                      <div className="w-11 h-11 rounded-full bg-white/25 backdrop-blur-md border border-white/40 flex items-center justify-center shadow-xl transform group-hover:scale-115 transition-all duration-300 group-hover:bg-[#fe2c55] group-hover:border-[#fe2c55]">
                        <Play className="w-5 h-5 text-white fill-white ml-0.5" />
                      </div>
                    </div>

                    {/* Sound Equalizer Tag */}
                    <div className="absolute top-10 right-2 pointer-events-none opacity-0 group-hover:opacity-100 transition-opacity duration-300 z-20">
                      <span className="p-1.5 rounded-full bg-black/60 text-white flex items-center justify-center backdrop-blur-sm">
                        <Volume2 className="w-3.5 h-3.5 text-[#25f4ee]" />
                      </span>
                    </div>

                    {/* Bottom Metadata in Video Overlay */}
                    <div className="absolute bottom-2 left-2.5 right-2.5 pointer-events-none z-20">
                      <p className="text-[10px] text-gray-300 font-medium truncate mb-0.5">
                        @{product.brand || "Shopee Top Seller"}
                      </p>
                      <h3 className="text-xs font-bold text-white line-clamp-2 leading-snug drop-shadow-sm mb-1.5">
                        {product.name}
                      </h3>

                      <div className="flex items-baseline gap-1.5">
                        <span className="text-sm font-black text-[#ffea00] drop-shadow-sm">
                          {formatPrice(product.price)}
                        </span>
                        {product.originalPrice && product.originalPrice > product.price && (
                          <span className="text-[10px] text-gray-400 line-through">
                            {formatPrice(product.originalPrice)}
                          </span>
                        )}
                      </div>

                      <div className="flex items-center justify-between text-[10px] text-gray-300 mt-1">
                        <span className="flex items-center gap-1">
                          ⭐ {product.rating || 5.0}
                        </span>
                        <span>Đã bán {product.sold || 100}+</span>
                      </div>
                    </div>
                  </div>

                  {/* Dual Action Buttons (Shopee Affiliate & TikTok Shop) */}
                  <div className="p-2 bg-[#18181b] border-t border-white/5 flex flex-col gap-1.5">
                    {/* Primary Button: Shopee Affiliate Direct */}
                    <button
                      onClick={(e) => handleOpenShopee(e, product.shopeeUrl)}
                      className="w-full py-1.5 px-2 rounded-xl bg-gradient-to-r from-[#ee4d2d] to-[#ff5722] hover:from-[#d73f1f] hover:to-[#ee4d2d] text-white text-[11px] font-bold flex items-center justify-center gap-1 shadow-sm transition-all duration-200"
                    >
                      <ShoppingBag className="w-3.5 h-3.5" />
                      Mua ngay Shopee
                      <ExternalLink className="w-3 h-3 ml-0.5 opacity-80" />
                    </button>

                    {/* Secondary Button: TikTok Shop Preview */}
                    <button
                      onClick={(e) => handleOpenTikTok(e, product)}
                      className="w-full py-1.5 px-2 rounded-xl bg-white/10 hover:bg-[#fe2c55] text-gray-200 hover:text-white text-[11px] font-semibold flex items-center justify-center gap-1 transition-all duration-200 border border-white/10"
                    >
                      <Play className="w-3 h-3 fill-current" />
                      Xem Video Review
                    </button>
                  </div>
                </div>
              );
            })}
          </div>

          {/* Load More Button */}
          {visibleCount < filteredProducts.length && (
            <div className="mt-8 text-center">
              <button
                onClick={() => setVisibleCount((prev) => prev + 24)}
                className="px-8 py-3 rounded-full bg-white/10 hover:bg-[#fe2c55] text-white font-bold text-sm transition-all duration-300 border border-white/20 hover:border-transparent shadow-lg inline-flex items-center gap-2"
              >
                <Sparkles className="w-4 h-4" />
                Xem thêm 24 sản phẩm khác ({visibleCount}/{filteredProducts.length})
              </button>
            </div>
          )}
        </div>
      </div>

      {/* Interactive TikTok Video Player Modal */}
      {activeVideoModal && (
        <div className="fixed inset-0 z-50 bg-black/80 backdrop-blur-md flex items-center justify-center p-4">
          <div className="relative w-full max-w-sm bg-[#18181b] rounded-3xl overflow-hidden border border-white/20 shadow-2xl flex flex-col">
            {/* Modal Header */}
            <div className="flex items-center justify-between p-3.5 bg-black/60 border-b border-white/10 text-white">
              <div className="flex items-center gap-2">
                <span className="w-2.5 h-2.5 rounded-full bg-[#fe2c55] animate-ping" />
                <span className="text-xs font-bold uppercase tracking-wider text-[#25f4ee]">
                  TikTok Review Video
                </span>
              </div>
              <button
                onClick={() => setActiveVideoModal(null)}
                className="w-7 h-7 rounded-full bg-white/10 flex items-center justify-center text-gray-300 hover:text-white"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            {/* Video Player Box */}
            <div className="relative aspect-[9/15] bg-black flex items-center justify-center overflow-hidden">
              <img
                src={activeVideoModal.image}
                alt={activeVideoModal.name}
                className="w-full h-full object-cover opacity-90"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-black via-transparent to-black/30" />
              
              <div className="absolute inset-0 flex flex-col items-center justify-center text-center p-6 text-white">
                <div className="w-16 h-16 rounded-full bg-[#fe2c55] flex items-center justify-center shadow-xl mb-3 animate-pulse">
                  <Play className="w-8 h-8 fill-white text-white ml-1" />
                </div>
                <p className="text-xs text-gray-300 max-w-xs mb-1">
                  Đang mở phiên bản TikTok Creator Showcase...
                </p>
                <p className="text-[11px] text-[#25f4ee] font-mono">
                  Mã Affiliate: {activeVideoModal.sku}
                </p>
              </div>

              {/* Product Info Bar in Modal */}
              <div className="absolute bottom-3 left-3 right-3 p-3 rounded-2xl bg-black/80 backdrop-blur-md border border-white/15">
                <p className="text-xs font-bold text-white line-clamp-1 mb-1">
                  {activeVideoModal.name}
                </p>
                <div className="flex items-baseline justify-between">
                  <span className="text-sm font-black text-[#ffea00]">
                    {formatPrice(activeVideoModal.price)}
                  </span>
                  <span className="text-[10px] text-gray-400">
                    Đã bán {activeVideoModal.sold || 100}+
                  </span>
                </div>
              </div>
            </div>

            {/* Modal Actions */}
            <div className="p-3 bg-[#121214] border-t border-white/10 flex flex-col sm:flex-row gap-2">
              <button
                onClick={() => {
                  if (activeVideoModal.shopeeUrl) {
                    window.open(activeVideoModal.shopeeUrl, "_blank", "noopener,noreferrer");
                  } else {
                    navigate(`/product/${activeVideoModal.id}`);
                  }
                }}
                className="flex-1 py-3 px-4 rounded-xl bg-gradient-to-r from-[#ee4d2d] to-[#ff5722] hover:from-[#d73f1f] hover:to-[#ee4d2d] text-white font-black text-xs flex items-center justify-center gap-1.5 shadow-lg shadow-orange-600/30 active:scale-95 transition-all"
              >
                <ShoppingBag className="w-4 h-4" />
                Mua ngay trên Shopee (Giảm {activeVideoModal.discount || 30}%)
                <ExternalLink className="w-3.5 h-3.5 ml-1 opacity-90" />
              </button>
              <button
                onClick={() => {
                  const query = encodeURIComponent(activeVideoModal.name || "hot trend shopee");
                  window.open(`https://www.tiktok.com/search?q=${query}`, "_blank", "noopener,noreferrer");
                }}
                className="py-3 px-4 rounded-xl bg-white/10 hover:bg-[#fe2c55] text-white font-bold text-xs flex items-center justify-center gap-1.5 border border-white/15 transition-all active:scale-95"
              >
                <Play className="w-3.5 h-3.5 fill-current" />
                Xem Review trên TikTok
                <ExternalLink className="w-3.5 h-3.5 ml-1 opacity-80" />
              </button>
            </div>
          </div>
        </div>
      )}
    </section>
  );
};

export default CategorySuggestions;
