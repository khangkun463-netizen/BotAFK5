# Hướng dẫn Deploy Bot lên Railway (Chạy 24/7 Miễn Phí)

## Bước 1: Chuẩn bị

### 1.1. Xóa TOKEN trong code
Code đã được cập nhật để dùng environment variables. **Không** đẩy TOKEN lên GitHub!

### 1.2. Push code lên GitHub
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/your-username/discord-afk-bot.git
git push -u origin main
```

## Bước 2: Deploy lên Railway

### 2.1. Tạo tài khoản Railway
1. Vào [railway.app](https://railway.app)
2. Đăng ký bằng GitHub (miễn phí $5/tháng credit)

### 2.2. Tạo project mới
1. Click **"New Project"**
2. Chọn **"Deploy from GitHub repo"**
3. Chọn repo `discord-afk-bot` của bạn

### 2.3. Thêm biến môi trường
1. Trong tab **"Variables"**, thêm:
   ```
   DISCORD_TOKEN = your_bot_token_here
   VOICE_CHANNEL_ID = 1260566708591132682
   AUDIO_SOURCE = https://www.youtube.com/watch?v=goAsIC5eJMs
   ```

### 2.4. Deploy
1. Railway sẽ tự động install dependencies từ `requirements.txt`
2. Chờ build hoàn tất (khoảng 2-5 phút)
3. Bot sẽ tự động chạy!

## Bước 3: Kiểm tra

1. Vào Discord, bot sẽ online 24/7
2. Vào voice channel đã set
3. Bot sẽ tự động join và phát nhạc

## Cấu trúc Files

```
discord-afk-bot/
├── botafk.py           # Main bot code
├── requirements.txt    # Dependencies
├── railway.json       # Railway config
├── start.sh           # Linux startup script
├── DEPLOY_RAILWAY.md  # This file
└── README.md          # Original README
```

## Xử lý sự cố

### FFmpeg not found
Railway sẽ tự cài FFmpeg. Nếu lỗi, kiểm tra logs trong Railway dashboard.

### Bot không vào voice
1. Kiểm tra VOICE_CHANNEL_ID có đúng không
2. Bot cần quyền "Connect" và "Speak" trong server

### Logs không hiện
Vào Railway dashboard → Deployments → View logs

## Lưu ý

- Railway free tier cho phép chạy 24/7
- Nếu bot không hoạt động, check logs trong Railway
- Đừng quên invite bot vào server với quyền đầy đủ

## Các lựa chọn khác

Nếu Railway không hoạt động, thử:
- **Render.com**: Cũng miễn phí, cấu hình tương tự
- **Replit**: Cần "Always On" (có thể mất phí)
- **VPS riêng**: Thuê VPS từ 50k/tháng
