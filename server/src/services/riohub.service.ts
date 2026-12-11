/**
 * RioHub TikTok Shop Affiliate API Service
 * Official integration for RioHub (RioMCN / Riokupon ecosystem)
 * Docs: https://riohub.vn/tiktok-shop-developer
 */
import crypto from 'crypto';

export interface GenerateLinkParams {
  productUrl: string;
  creatorUsername?: string;
  subId?: string;
  subId1?: string;
  subId2?: string;
  subId3?: string;
  subId4?: string;
}

export class RioHubService {
  private apiKey: string;
  private secretKey: string;
  private defaultCreator: string;
  private baseUrls: string[];

  constructor() {
    this.apiKey = process.env.RIOHUB_API_KEY || '';
    this.secretKey = process.env.RIOHUB_SECRET_KEY || '';
    this.defaultCreator = process.env.RIOHUB_CREATOR_USERNAME || '';
    this.baseUrls = [
      'https://riohub.vn/api/v1',
      'https://riohub.riokupon.com/api/v1',
      'https://riohub.riokupon.me/api/v1'
    ];
  }

  public isConfigured(): boolean {
    return Boolean(this.apiKey && this.apiKey.trim().length > 0);
  }

  public getApiKeyPrefix(): string {
    if (!this.apiKey) return 'Chưa cấu hình';
    return `${this.apiKey.substring(0, 12)}...`;
  }

  /**
   * Helper request với cơ chế tự động chuyển đổi sang tên miền dự phòng
   */
  private async request(endpoint: string, options: RequestInit = {}): Promise<any> {
    const headers: Record<string, string> = {
      'Content-Type': 'application/json',
      'X-Riohub-Api-Key': this.apiKey,
      ...((options.headers as any) || {}),
    };

    let lastError: any = null;

    for (const baseUrl of this.baseUrls) {
      try {
        const fullUrl = `${baseUrl}${endpoint.startsWith('/') ? '' : '/'}${endpoint}`;
        const res = await fetch(fullUrl, {
          ...options,
          headers,
        });

        const data = await res.json().catch(() => null);

        if (res.status === 401) {
          throw new Error('API Key không hợp lệ hoặc đã bị thu hồi (401)');
        }
        if (res.status === 403) {
          throw new Error(
            data?.message ||
              'Creator chưa được kết nối với tài khoản RioHub của bạn (403 Forbidden). Hãy vào riohub.vn/tiktok-shop để bấm Kết nối TikTok.'
          );
        }
        if (res.status === 422) {
          throw new Error(data?.message || 'Sản phẩm không đủ điều kiện hoa hồng hoặc URL không đúng');
        }
        if (res.status === 429) {
          const retryAfter = res.headers.get('Retry-After') || '60';
          throw new Error(`Đã vượt quá giới hạn request (429 Rate Limit). Thử lại sau ${retryAfter}s`);
        }

        if (res.status >= 500) {
          throw new Error(`RioHub Server Error HTTP ${res.status}`);
        }

        return data;
      } catch (err: any) {
        lastError = err;
        console.warn(`[RioHub API] Endpoint ${endpoint}: ${err.message}. Thử tên miền dự phòng...`);
      }
    }

    throw lastError || new Error('Không thể kết nối tới các máy chủ RioHub API');
  }

  /**
   * Tạo link TikTok Shop Affiliate kèm gắn hoa hồng và mã sub_id
   * Gọi POST /partner/tiktok/affiliate/product-links hoặc /links
   */
  public async generateAffiliateLink(params: GenerateLinkParams): Promise<{
    success: boolean;
    affiliateLink?: string;
    productInfo?: any;
    error?: string;
  }> {
    if (!this.isConfigured()) {
      return {
        success: false,
        error: 'Chưa cấu hình RIOHUB_API_KEY trong file server/.env',
      };
    }

    const creator = params.creatorUsername || this.defaultCreator;
    if (!creator) {
      return {
        success: false,
        error: 'Chưa có creator_username. Hãy liên kết tài khoản TikTok tại riohub.vn/tiktok-shop và điền username vào .env',
      };
    }

    // Ghép tối đa 4 sub_id phân tách bằng dấu '-' (theo chuẩn RioHub: sub1-sub2-sub3-sub4)
    let subIdFormatted = params.subId;
    if (!subIdFormatted) {
      const s1 = (params.subId1 || 'mercy_web').replace(/-/g, '_');
      const s2 = (params.subId2 || 'ps5_stream').replace(/-/g, '_');
      const s3 = (params.subId3 || '').replace(/-/g, '_');
      const s4 = (params.subId4 || '').replace(/-/g, '_');
      subIdFormatted = `${s1}-${s2}-${s3}-${s4}`;
    }

    try {
      const payload = {
        creator_username: creator,
        product_url: params.productUrl,
        sub_id: subIdFormatted,
      };

      // Ưu tiên endpoint /product-links để lấy cả link lẫn metadata sản phẩm
      const res = await this.request('/partner/tiktok/affiliate/product-links', {
        method: 'POST',
        body: JSON.stringify(payload),
      });

      if (res && res.affiliate_link) {
        return {
          success: true,
          affiliateLink: res.affiliate_link,
          productInfo: res.product || null,
        };
      }

      return {
        success: false,
        error: res?.error?.message || res?.message || 'Không thể tạo link TikTok Shop qua RioHub',
      };
    } catch (err: any) {
      return {
        success: false,
        error: err?.message || 'Lỗi kết nối RioHub',
      };
    }
  }

  /**
   * Lấy danh sách sản phẩm bán chạy toàn sàn TikTok Shop VN (1D, 7D, 30D)
   * GET /partner/tiktok/affiliate/bestselling-products
   */
  public async getBestsellingProducts(creatorUsername?: string, timeSlot: '1D' | '7D' | '30D' = '7D', limit: number = 50): Promise<any> {
    if (!this.isConfigured()) {
      return { success: false, error: 'Chưa cấu hình RIOHUB_API_KEY' };
    }

    const creator = creatorUsername || this.defaultCreator;
    try {
      const endpoint = `/partner/tiktok/affiliate/bestselling-products?creator_username=${encodeURIComponent(
        creator
      )}&time_slot=${timeSlot}&limit=${limit}`;
      const res = await this.request(endpoint, { method: 'GET' });
      return { success: true, data: res };
    } catch (err: any) {
      return { success: false, error: err?.message };
    }
  }

  /**
   * Lấy danh sách đơn hàng & hoa hồng TikTok Shop
   * GET /partner/tiktok/affiliate/orders
   */
  public async getOrders(creatorUsername?: string, page: number = 1, pageSize: number = 50): Promise<any> {
    if (!this.isConfigured()) {
      return { success: false, error: 'Chưa cấu hình RIOHUB_API_KEY' };
    }

    const creator = creatorUsername || this.defaultCreator;
    try {
      const endpoint = `/partner/tiktok/affiliate/orders?creator_username=${encodeURIComponent(
        creator
      )}&page=${page}&page_size=${pageSize}`;
      const res = await this.request(endpoint, { method: 'GET' });
      return { success: true, data: res };
    } catch (err: any) {
      return { success: false, error: err?.message };
    }
  }

  /**
   * Xác thực chữ ký HMAC-SHA256 từ webhook postback của RioHub
   * Header: X-Riohub-Signature: t=<unix_ts>,v1=<hex>
   * v1 = HMAC-SHA256(key = signing_secret, message = t + "." + raw_body)
   */
  public verifyWebhookSignature(rawBody: string, signatureHeader: string): boolean {
    if (!this.secretKey || !signatureHeader) return true;
    try {
      const parts: Record<string, string> = {};
      signatureHeader.split(',').forEach((part) => {
        const [k, v] = part.split('=');
        if (k && v) parts[k.trim()] = v.trim();
      });

      const t = parts['t'];
      const v1 = parts['v1'];
      if (!t || !v1) return false;

      const message = `${t}.${rawBody}`;
      const hmac = crypto.createHmac('sha256', this.secretKey);
      const computed = hmac.update(message).digest('hex');
      return crypto.timingSafeEqual(Buffer.from(computed), Buffer.from(v1));
    } catch {
      return false;
    }
  }
}

export const rioHubService = new RioHubService();
