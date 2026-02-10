# Hướng dẫn Deploy Bot lên Render.com (Miễn Phí 24/7)

## Render.com Free Tier
✅ **Chạy 24/7 miễn phí** - Không bị "ngủ" như Glitch
- Web Service: 750 giờ/tháng (đủ cho 1 bot 24/7)
- Hỗ trợ FFmpeg sẵn

---

## Bước 1: Chuẩn bị

### 1.1. Đẩy code lên GitHub
```bash
git init
git add .
git commit -m "Deploy to Render"
git remote add origin https://github.com/your-username/discord-afk-bot.git
git push -u origin main
```

### 1.2. Cập nhật code cho Render
Tạo **`.env`** file để lưu secrets (không đẩy lên GitHub!):
```
DISCORD_TOKEN=your_bot_token_here
VOICE_CHANNEL_ID=1260566708591132682
AUDIO_SOURCE=https://www.youtube.com/watch?v=goAsIC5eJMs
```

### 1.3. Tạo Procfile cho Render
Tạo file **`Procfile`** (không có extension):
```
worker: python botafk.py
```

---

## Bước 2: Deploy lên Render

### 2.1. Tạo tài khoản
1. Vào [render.com](https://render.com)
2. Đăng ký bằng GitHub (miễn phí)

### 2.2. Tạo Web Service
1. Click **"New +"** → **"Web Service"**
2. Connect GitHub repo của bạn
3. Cấu hình:
   | Setting | Value |
   |---------|-------|
   | Name | `discord-afk-bot` |
   | Environment | `Python 3` |
   | Build Command | `pip install -r requirements.txt` |
   | Start Command | `python botafk.py` |

### 2.3. Thêm Environment Variables
1. Scroll xuống phần **"Environment Variables"**
2. Thêm từng biến:
   ```
   DISCORD_TOKEN = your_bot_token_here
   VOICE_CHANNEL_ID = 1260566708591132682
   AUDIO_SOURCE = https://www.youtube.com/watch?v=goAsIC5eJMs
   ```

### 2.4. Deploy
1. Click **"Create Web Service"**
2. Render sẽ tự động build và chạy
3. Xem logs để kiểm tra

---

## Bước 3: Kiểm tra

### Logs
Vào Render dashboard → Chọn service → **"Logs"**

### Bot online?
1. Vào Discord
2. Bot sẽ online 24/7
3. Tự động join voice channel

---

## Xử lý sự cố

### "ModuleNotFoundError"
- Kiểm tra `requirements.txt` đã đầy đủ chưa
- Render sẽ tự cài khi chạy `pip install`

### FFmpeg not found
- Render Linux có FFmpeg sẵn
- Để `FFMPEG_PATH = None` trong code

### Bot không vào voice
1. Kiểm tra VOICE_CHANNEL_ID
2. Bot cần quyền **"Connect"** và **"Speak"**
3. Invite bot với quyền đầy đủ

### Bot restart liên tục
- Check logs để xem lỗi
- Có thể do TOKEN sai

---

## So sánh các nền tảng

| Nền tảng | Free Tier | Uptime | FFmpeg | Khuyên dùng |
|----------|-----------|--------|--------|-------------|
| **Render** | ✅ 750h/tháng | **24/7** | ✅ Sẵn | ✅✅ |
| Railway | $5 credit | 24/7 | ✅ Sẵn | ✅✅ |
| Glitch | ✅ Miễn phí | ~95% (ngủ) | ❌ Cần Pro | ⚠️ |
| VPS | ~50k/tháng | 24/7 | Tự cài | ✅ |

---

## Cấu trúc Files

```
discord-afk-bot/
├── botafk.py           # Main bot
├── requirements.txt    # Dependencies
├── Procfile           # Render config (quan trọng!)
├── railway.json       # Railway config
├── DEPLOY_RENDER.md   # This file
└── README.md
```

---

## Lưu ý quan trọng

⚠️ **KHÔNG** đẩy TOKEN lên GitHub!

Dùng **Environment Variables** trong Render dashboard để lưu TOKEN.

---

## Kết luận

**Render.com** là lựa chọn tốt nhất để chạy bot 24/7 miễn phí!
- Không cần cấu hình phức tạp
- FFmpeg có sẵn
- Logs dễ xem
- Stable và đáng tin cậy
