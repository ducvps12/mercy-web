import React, { useState, useEffect, useMemo } from "react";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import { apiGet } from "@/lib/api";
import { Download, Search, ExternalLink, Copy, Check, ShoppingBag, Tag, ArrowUpDown } from "lucide-react";
import { toast } from "sonner";
import { Helmet } from "react-helmet-async";

interface ProductItem {
  id: number;
  product_id?: string;
  name: string;
  category_name?: string;
  category?: string;
  price: number;
  original_price?: number;
  originalPrice?: number;
  discount?: number;
  sold?: number;
  shopee_url?: string;
  shopeeUrl?: string;
  image?: string;
  image_url?: string;
}

const ShopeeLinks = () => {
  const [products, setProducts] = useState<ProductItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState("");
  const [selectedCat, setSelectedCat] = useState("all");
  const [copiedId, setCopiedId] = useState<number | null>(null);

  useEffect(() => {
    const fetchAll = async () => {
      try {
        const data = await apiGet("/products?limit=500");
        if (Array.isArray(data)) {
          const shopeeList = data.filter((p: any) => p.shopee_url || p.shopeeUrl);
          setProducts(shopeeList);
        }
      } catch (err) {
        console.error("Failed to load products", err);
      } finally {
        setLoading(false);
      }
    };
    fetchAll();
  }, []);

  const categories = useMemo(() => {
    const cats = new Set<string>();
    products.forEach((p) => {
      const c = p.category_name || p.category;
      if (c) cats.add(c);
    });
    return Array.from(cats);
  }, [products]);

  const filtered = useMemo(() => {
    const q = search.toLowerCase().trim();
    return products.filter((p) => {
      const c = p.category_name || p.category || "";
      const matchCat = selectedCat === "all" || c === selectedCat;
      const matchSearch = !q || p.name.toLowerCase().includes(q) || c.toLowerCase().includes(q);
      return matchCat && matchSearch;
    });
  }, [products, search, selectedCat]);

  const handleCopy = (id: number, url: string) => {
    navigator.clipboard.writeText(url);
    setCopiedId(id);
    toast.success("Đã sao chép link Shopee Affiliate!");
    setTimeout(() => setCopiedId(null), 2000);
  };

  const downloadCSV = () => {
    window.open("http://163.61.111.226/public/shopee_300_products.csv", "_blank");
  };

  const downloadTXT = () => {
    window.open("http://163.61.111.226/public/shopee_300_links.txt", "_blank");
  };

  const downloadJSON = () => {
    window.open("http://163.61.111.226/public/shopee_300_products.json", "_blank");
  };

  return (
    <div className="min-h-screen bg-[#0F172A] text-slate-100 flex flex-col font-sans">
      <Helmet>
        <title>Kho 300+ Link Shopee Affiliate - Mercy Store</title>
        <meta name="description" content="Danh sách 300+ link Shopee Affiliate hoa hồng cao, cho phép tải trọn bộ file Excel CSV và TXT." />
      </Helmet>
      <Header />

      <main className="flex-1 max-w-7xl w-full mx-auto px-4 py-8">
        {/* Banner Card */}
        <div className="relative rounded-2xl bg-gradient-to-r from-slate-900 via-slate-800 to-slate-900 border border-slate-700/60 p-6 md:p-10 mb-8 shadow-2xl overflow-hidden">
          <div className="absolute -right-20 -top-20 w-80 h-80 bg-red-500/10 rounded-full blur-3xl pointer-events-none" />
          
          <div className="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-6">
            <div>
              <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-bold bg-red-500/15 border border-red-500/30 text-red-400 mb-3">
                <ShoppingBag className="w-3.5 h-3.5" />
                SHOPEE AFFILIATE DATABASE • MERCY STORE
              </div>
              <h1 className="text-2xl md:text-4xl font-extrabold text-white tracking-tight">
                Kho <span className="text-[#EE4D2D]">300+ Link Shopee Affiliate</span>
              </h1>
              <p className="text-slate-400 text-sm md:text-base mt-2 max-w-2xl leading-relaxed">
                Đầy đủ link tiếp thị liên kết Shopee chính hãng, cập nhật giá deal, voucher Freeship và hoa hồng cao nhất. Bạn có thể tra cứu và tải về trọn bộ bên dưới.
              </p>
            </div>

            <div className="flex flex-wrap gap-2.5">
              <button
                onClick={downloadCSV}
                className="flex items-center gap-2 px-4 py-3 rounded-xl bg-gradient-to-r from-[#EE4D2D] to-[#FF6842] hover:opacity-90 text-white font-bold text-sm shadow-lg shadow-red-500/25 transition-all transform active:scale-95"
              >
                <Download className="w-4 h-4" />
                Tải Excel (.CSV)
              </button>
              <button
                onClick={downloadTXT}
                className="flex items-center gap-2 px-4 py-3 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-600 font-bold text-sm transition-all"
              >
                <Download className="w-4 h-4" />
                Tải Text (.TXT)
              </button>
              <button
                onClick={downloadJSON}
                className="flex items-center gap-2 px-4 py-3 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-600 font-bold text-sm transition-all"
              >
                <Download className="w-4 h-4" />
                Tải JSON
              </button>
            </div>
          </div>

          {/* Quick Stats */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 mt-8 pt-6 border-t border-slate-700/50">
            <div className="bg-slate-900/60 border border-slate-800 p-4 rounded-xl">
              <div className="text-2xl font-black text-white">{filtered.length}</div>
              <div className="text-xs font-semibold text-slate-400 mt-0.5">SẢN PHẨM HIỂN THỊ</div>
            </div>
            <div className="bg-slate-900/60 border border-slate-800 p-4 rounded-xl">
              <div className="text-2xl font-black text-amber-400">-70%</div>
              <div className="text-xs font-semibold text-slate-400 mt-0.5">GIẢM GIÁ TỐI ĐA</div>
            </div>
            <div className="bg-slate-900/60 border border-slate-800 p-4 rounded-xl">
              <div className="text-2xl font-black text-emerald-400">100%</div>
              <div className="text-xs font-semibold text-slate-400 mt-0.5">TRACKING CHUẨN KOC</div>
            </div>
            <div className="bg-slate-900/60 border border-slate-800 p-4 rounded-xl">
              <div className="text-2xl font-black text-red-400">0đ</div>
              <div className="text-xs font-semibold text-slate-400 mt-0.5">FREESHIP EXTRA TOÀN QUỐC</div>
            </div>
          </div>
        </div>

        {/* Filter Bar */}
        <div className="bg-slate-800/80 border border-slate-700 rounded-2xl p-4 mb-6 flex flex-col md:flex-row gap-4 items-center justify-between">
          <div className="relative w-full md:w-96">
            <Search className="w-4 h-4 absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" />
            <input
              type="text"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Tìm theo tên sản phẩm, danh mục..."
              className="w-full pl-10 pr-4 py-2.5 bg-slate-900/90 border border-slate-700 rounded-xl text-sm text-white placeholder-slate-400 focus:outline-none focus:border-red-500"
            />
          </div>

          <div className="flex gap-2 overflow-x-auto w-full md:w-auto pb-1 md:pb-0 scrollbar-none">
            <button
              onClick={() => setSelectedCat("all")}
              className={`px-3 py-1.5 rounded-lg text-xs font-bold whitespace-nowrap transition-colors ${
                selectedCat === "all" ? "bg-[#EE4D2D] text-white" : "bg-slate-900 text-slate-400 hover:text-white"
              }`}
            >
              Tất cả ({products.length})
            </button>
            {categories.map((c) => (
              <button
                key={c}
                onClick={() => setSelectedCat(c)}
                className={`px-3 py-1.5 rounded-lg text-xs font-bold whitespace-nowrap transition-colors ${
                  selectedCat === c ? "bg-[#EE4D2D] text-white" : "bg-slate-900 text-slate-400 hover:text-white"
                }`}
              >
                {c}
              </button>
            ))}
          </div>
        </div>

        {/* Products Table */}
        <div className="bg-slate-800/60 border border-slate-700/80 rounded-2xl overflow-hidden shadow-xl">
          <div className="overflow-x-auto">
            <table className="w-full text-left text-sm">
              <thead className="bg-slate-900/80 text-slate-400 text-xs uppercase font-bold tracking-wider border-b border-slate-700">
                <tr>
                  <th className="py-4 px-4 w-12 text-center">STT</th>
                  <th className="py-4 px-4">Sản Phẩm</th>
                  <th className="py-4 px-4">Danh Mục</th>
                  <th className="py-4 px-4">Giá Ưu Đãi</th>
                  <th className="py-4 px-4">Đã Bán</th>
                  <th className="py-4 px-4 text-right">Thao Tác</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-700/40">
                {loading ? (
                  <tr>
                    <td colSpan={6} className="py-12 text-center text-slate-400">
                      Đang tải danh sách 300+ sản phẩm...
                    </td>
                  </tr>
                ) : filtered.length === 0 ? (
                  <tr>
                    <td colSpan={6} className="py-12 text-center text-slate-400">
                      Không tìm thấy sản phẩm nào phù hợp với từ khóa "{search}"
                    </td>
                  </tr>
                ) : (
                  filtered.map((p, idx) => {
                    const url = p.shopee_url || p.shopeeUrl || "";
                    const cat = p.category_name || p.category || "Khác";
                    const origPrice = p.original_price || p.originalPrice || 0;
                    const img = p.image_url || p.image || "https://cf.shopee.vn/file/vn-11134208-81ztc-mrpq5g2gsphc22";

                    return (
                      <tr key={p.id} className="hover:bg-slate-700/30 transition-colors">
                        <td className="py-3 px-4 text-center font-bold text-slate-400">
                          #{idx + 1}
                        </td>
                        <td className="py-3 px-4">
                          <div className="flex items-center gap-3 max-w-md">
                            <img
                              src={img}
                              alt={p.name}
                              className="w-12 h-12 object-cover rounded-lg border border-slate-700 bg-slate-900 shrink-0"
                              loading="lazy"
                              onError={(e: any) => {
                                e.target.src = "https://cf.shopee.vn/file/vn-11134208-81ztc-mrpq5g2gsphc22";
                              }}
                            />
                            <span className="font-semibold text-slate-200 line-clamp-2 leading-snug">
                              {p.name}
                            </span>
                          </div>
                        </td>
                        <td className="py-3 px-4">
                          <span className="inline-block px-2.5 py-1 rounded-md text-xs font-semibold bg-slate-900 text-slate-300 border border-slate-700/80 whitespace-nowrap">
                            {cat}
                          </span>
                        </td>
                        <td className="py-3 px-4 whitespace-nowrap">
                          <div className="flex flex-col">
                            <span className="font-bold text-[#FF5722] text-base">
                              {p.price.toLocaleString("vi-VN")}đ
                            </span>
                            {origPrice > p.price && (
                              <span className="text-xs text-slate-400 line-through">
                                {origPrice.toLocaleString("vi-VN")}đ
                              </span>
                            )}
                          </div>
                        </td>
                        <td className="py-3 px-4 font-semibold text-slate-300 whitespace-nowrap">
                          {p.sold ? p.sold.toLocaleString() : 0}
                        </td>
                        <td className="py-3 px-4 text-right whitespace-nowrap">
                          <div className="flex items-center justify-end gap-2">
                            <button
                              onClick={() => handleCopy(p.id, url)}
                              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-slate-700 hover:bg-slate-600 text-slate-200 font-bold text-xs transition-colors"
                            >
                              {copiedId === p.id ? (
                                <>
                                  <Check className="w-3.5 h-3.5 text-emerald-400" />
                                  Đã Copy
                                </>
                              ) : (
                                <>
                                  <Copy className="w-3.5 h-3.5" />
                                  Copy Link
                                </>
                              )}
                            </button>
                            <a
                              href={url}
                              target="_blank"
                              rel="noopener noreferrer"
                              className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-lg bg-[#EE4D2D] hover:bg-[#D73211] text-white font-bold text-xs shadow-sm transition-colors"
                            >
                              <ExternalLink className="w-3.5 h-3.5" />
                              Shopee
                            </a>
                          </div>
                        </td>
                      </tr>
                    );
                  })
                )}
              </tbody>
            </table>
          </div>
        </div>
      </main>

      <Footer />
    </div>
  );
};

export default ShopeeLinks;
