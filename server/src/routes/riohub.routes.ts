/**
 * RioHub API Controller Routes
 * /api/riohub/...
 */
import express from 'express';
import { rioHubService } from '../services/riohub.service';

const router = express.Router();

// Kiểm tra trạng thái cấu hình
router.get('/status', (req, res) => {
  res.json({
    configured: rioHubService.isConfigured(),
    key_prefix: rioHubService.getApiKeyPrefix(),
    docs: 'https://riohub.vn/tiktok-shop-developer',
    endpoints: [
      'POST /api/riohub/generate-link',
      'GET /api/riohub/bestselling',
      'GET /api/riohub/orders',
      'POST /api/riohub/webhook',
    ],
  });
});

// Tạo link TikTok Affiliate
router.post('/generate-link', async (req, res) => {
  const { product_url, creator_username, sub_id, sub_id_1, sub_id_2, sub_id_3, sub_id_4 } = req.body;
  if (!product_url) {
    return res.status(400).json({ error: 'Thiếu trường product_url' });
  }

  const result = await rioHubService.generateAffiliateLink({
    productUrl: product_url,
    creatorUsername: creator_username,
    subId: sub_id,
    subId1: sub_id_1,
    subId2: sub_id_2,
    subId3: sub_id_3,
    subId4: sub_id_4,
  });

  if (!result.success) {
    return res.status(400).json(result);
  }

  res.json(result);
});

// Lấy danh sách sản phẩm bán chạy TikTok Shop
router.get('/bestselling', async (req, res) => {
  const creatorUsername = req.query.creator_username as string | undefined;
  const timeSlot = ((req.query.time_slot || req.query.timeframe) as any) || '7D';
  const limit = parseInt(req.query.limit as string) || 50;

  const result = await rioHubService.getBestsellingProducts(creatorUsername, timeSlot, limit);
  res.json(result);
});

// Lấy danh sách đơn hàng & hoa hồng
router.get('/orders', async (req, res) => {
  const creatorUsername = req.query.creator_username as string | undefined;
  const page = parseInt(req.query.page as string) || 1;
  const pageSize = parseInt((req.query.page_size || req.query.limit) as string) || 50;

  const result = await rioHubService.getOrders(creatorUsername, page, pageSize);
  res.json(result);
});

// Nhận Webhook Postback đơn hàng tự động từ RioHub
router.post('/webhook', express.raw({ type: 'application/json' }), (req, res) => {
  const signature = req.headers['x-riohub-signature'] as string;
  const rawBody = req.body ? req.body.toString('utf-8') : '';

  if (signature && !rioHubService.verifyWebhookSignature(rawBody, signature)) {
    return res.status(401).json({ error: 'Chữ ký HMAC không hợp lệ' });
  }

  let event: any = {};
  try {
    event = JSON.parse(rawBody);
  } catch {
    event = req.body;
  }

  console.log('[RioHub Webhook] Nhận thông báo đơn hàng mới:', event);
  
  // Trả về 200 OK ngay cho RioHub trong 5 giây theo yêu cầu kỹ thuật
  res.json({ received: true, timestamp: Date.now() });
});

export default router;
