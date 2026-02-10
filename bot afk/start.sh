#!/bin/bash
# Script khởi động bot cho Linux/Railway

# Cài đặt FFmpeg nếu chưa có
if ! command -v ffmpeg &> /dev/null; then
    apt-get update && apt-get install -y ffmpeg
fi

# Chạy bot
python botafk.py
