# Hướng dẫn Deploy Bot lên Glitch.com (Miễn Phí)

## Lưu ý quan trọng về Glitch
⚠️ Glitch **miễn phí** nhưng bot sẽ **"ngủ"** sau 5 phút không hoạt động và cần ~30 giây để thức dậy.

Nếu cần bot chạy **24/7 thực sự**, dùng **Railway** hoặc **Render.com** (hướng dẫn trong `DEPLOY_RAILWAY.md`).

---

## Bước 1: Chuẩn bị code

### 1.1. Cập nhật botafk.py để dùng Secret
Glitch dùng `.env` file để lưu secrets:

1. Trong Glitch, click **".env"** 
2. Thêm:
   ```
   DISCORD_TOKEN=your_bot_token_here
   VOICE_CHANNEL_ID=1260566708591132682
   AUDIO_SOURCE=https://www.youtube.com/watch?v=goAsIC5eJMs
   ```

### 1.2. Xóa TOKEN trong code
**Không** đẩy TOKEN lên GitHub! Đã cập nhật `botafk.py` để dùng environment variables.

---

## Bước 2: Deploy lên Glitch

### Cách 1: Remix từ project có sẵn
1. Vào: [glitch.com/~discord-afk-bot](https://glitch.com/~discord-afk-bot) (nếu có)
2. Click **"Remix"** để tạo bản sao

### Cách 2: Tạo mới
1. Vào [glitch.com](https://glitch.com)
2. Click **"New Project"** → **"glitch-hello-python"**
3. Xóa code mặc định, paste code từ repo của bạn

### Cách 3: Import từ GitHub
1. Tạo project mới
2. Click **"Advanced Options"** → **"Import from GitHub"**
3. Nhập: `your-username/discord-afk-bot`

---

## Bước 3: Cấu hình trong Glitch

### 3.1. Thêm Secrets
Click **".env"** và thêm:
```
DISCORD_TOKEN=MTQ3MDg1MTM5NDQ0MDUzMjE4Ng.GFNpAg.xxx
VOICE_CHANNEL_ID=1260566708591132682
AUDIO_SOURCE=https://www.youtube.com/watch?v=goAsIC5eJMs
```

### 3.2. Cài FFmpeg
Glitch cần FFmpeg để phát nhạc. Thêm vào `package.json`:

```json
{
  "name": "discord-afk-bot",
  "version": "1.0.0",
  "description": "Discord AFK Voice Bot",
  "main": "botafk.py",
  "scripts": {
    "start": "python botafk.py"
  },
  "dependencies": {
    "discord.py": "^2.3.2",
    "yt-dlp": "^2024.10.7"
  }
}
```

**Thực tế trên Glitch**: FFmpeg thường đã được cài sẵn. Nếu lỗi, cần nâng cấp lên **Glitch Pro** để chạy `apt-get install ffmpeg`.

---

## Bước 4: Chạy bot

1. Click **"Tools"** → **"Terminal"**
2. Gõ: `pip install -r requirements.txt`
3. Gõ: `python botafk.py`
4. Bot sẽ chạy trong terminal

---

## Giữ bot hoạt động trên Glitch

### Cách 1: Dùng "Always On" (Cần Glitch Pro)
- Upgrade lên Glitch Pro ($8/tháng)
- Vào **"Tools"** → **"Ping"** → Bật **"Always On"**

### Cách 2: Dùng Cron-job miễn phí
Tạo file `cron.json`:
```json
{
  "cron": [
    {
      "url": "https://your-project.glitch.me/",
      "schedule": "*/5 * * * *"
    }
  ]
}
```
Dùng [cron-job.org](https://cron-job.org) để ping bot mỗi 5 phút.

### Cách 3: Dùng UptimeRobot
1. Tạo account [uptimerobot.com](https://uptimerobot.com)
2. Tạo "HTTP(s) Monitor"
3. Nhập URL: `https://your-project.glitch.me/`
4. Interval: 5 phút

**Lưu ý**: Bot cần có web server để respond ping. Thêm endpoint vào `botafk.py`:

```python
from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return 'Bot is running!'

# Thêm vào main():
import threading
threading.Thread(target=lambda: app.run(host='0.0.0.0', port=3000)).start()
```

---

## Xử lý sự cố

### "Application error" trong logs
- Kiểm tra `.env` đã đúng chưa
- Restart: **"Tools"** → **"Restart"**

### Bot không phát nhạc
- FFmpeg cần được cài (cần Glitch Pro)
- Hoặc chuyển sang dùng Railway/Render

### Bot bị kick khỏi voice
- Kiểm tra VOICE_CHANNEL_ID
- Bot cần quyền "Connect" và "Speak"

---

## So sánh Glitch vs Railway

| Tính năng | Glitch (Free) | Railway (Free) |
|-----------|---------------|----------------|
| Giá | Miễn phí | $5 credit/tháng |
| Uptime | ~95% (ngủ 5 phút) | **100% 24/7** |
| FFmpeg | Cần Pro | Tự cài |
| Dễ dùng | ★★★★★ | ★★★★☆ |
| Khuyên dùng | ❌ | ✅ |

**Khuyên**: Dùng **Railway** để bot chạy 24/7 thực sự!
