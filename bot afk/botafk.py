import discord
from discord.ext import commands
import asyncio
import json
import os
import yt_dlp

# ==================== WEB SERVER CHO GLITCH ====================
try:
    from flask import Flask
    from threading import Thread
    app = Flask(__name__)
    
    @app.route('/')
    def home():
        return 'Bot is running!'
    
    def run_web():
        app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 3000)))
    
    def start_web_server():
        Thread(target=run_web, daemon=True).start()
        print('Web server started for Glitch ping!')

except ImportError:
    def start_web_server():
        print('Flask not installed - skipping web server')
# ==================== CẤU HÌNH ====================
# TOKEN Discord Bot - Ưu tiên environment variable
TOKEN = os.environ.get('DISCORD_TOKEN', 'MTQ3MDg1MTM5NDQ0MDUzMjE4Ng.GFNpAg.BFvjeWqXXUsjMFl7DP7mjOX0EA3ltYbowK0SQQ')

# Voice Channel ID
VOICE_CHANNEL_ID = int(os.environ.get('VOICE_CHANNEL_ID', '1260566708591132682'))

# Link nhạc từ internet (hỗ trợ MP3 direct link, YouTube, Stream, v.v.)
AUDIO_SOURCE = os.environ.get('AUDIO_SOURCE', 'https://www.youtube.com/watch?v=goAsIC5eJMs')

# Đường dẫn FFmpeg (Linux/Render: None, Windows: 'C:/ffmpeg/bin/ffmpeg.exe')
FFMPEG_PATH = os.environ.get('FFMPEG_PATH', None)
# ==================== CẤU HÌNH ====================

intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

bot = commands.Bot(command_prefix='!', intents=intents)
voice_client = None

def check_ffmpeg():
    """Kiểm tra FFmpeg có được cài đặt không"""
    import shutil
    ffmpeg_path = shutil.which('ffmpeg')
    if ffmpeg_path:
        print(f'FFmpeg found: {ffmpeg_path}')
        return True
    
    if FFMPEG_PATH and os.path.exists(FFMPEG_PATH):
        print(f'FFmpeg configured: {FFMPEG_PATH}')
        return True
    
    print('WARNING: FFmpeg not found! Please install FFmpeg:')
    print('  Windows: choco install ffmpeg hoặc download từ ffmpeg.org')
    print('  Linux: sudo apt install ffmpeg')
    print('  MacOS: brew install ffmpeg')
    return False

def get_youtube_url(url):
    """Lấy link audio trực tiếp từ YouTube sử dụng yt-dlp"""
    ydl_opts = {
        'format': 'bestaudio/best',
        'quiet': True,
        'no_warnings': True,
        'outtmpl': '%(ext)s)s',  # Dummy template, không lưu file
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            # Lấy URL audio trực tiếp
            audio_url = info.get('url')
            print(f'YouTube URL extracted: {audio_url[:50]}...')
            return audio_url
    except Exception as e:
        print(f'Lỗi yt-dlp: {e}')
        return None

def get_audio_source():
    """Tạo audio source từ file, link, hoặc YouTube"""
    global FFMPEG_PATH
    
    # Kiểm tra YouTube URL
    if 'youtube.com' in AUDIO_SOURCE or 'youtu.be' in AUDIO_SOURCE:
        print(f'Phát hiện YouTube URL: {AUDIO_SOURCE}')
        youtube_url = get_youtube_url(AUDIO_SOURCE)
        if youtube_url:
            try:
                ffmpeg_options = {
                    'executable': FFMPEG_PATH,
                    'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
                    'options': '-vn'
                }
                audio = discord.FFmpegPCMAudio(youtube_url, **ffmpeg_options)
                source = discord.PCMVolumeTransformer(audio, volume=0.5)
                print('YouTube audio source created!')
                return source
            except Exception as e:
                print(f'Lỗi tạo YouTube audio: {e}')
                
    # Kiểm tra file local
    if os.path.exists(AUDIO_SOURCE):
        print(f'Using local file: {AUDIO_SOURCE}')
        print(f'File size: {os.path.getsize(AUDIO_SOURCE)} bytes')
        
        # Thử tạo FFmpeg audio
        try:
            ffmpeg_options = {
                'executable': FFMPEG_PATH,
                'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
                'options': '-vn -ac 2 -ar 48000 -ab 128k'
            }
            audio = discord.FFmpegPCMAudio(AUDIO_SOURCE, **ffmpeg_options)
            source = discord.PCMVolumeTransformer(audio, volume=0.5)
            print('Audio source created successfully!')
            return source
        except Exception as e:
            print(f'Lỗi tạo audio: {e}')
            
            # Thử không có options
            try:
                audio = discord.FFmpegPCMAudio(AUDIO_SOURCE, executable=FFMPEG_PATH)
                source = discord.PCMVolumeTransformer(audio, volume=0.5)
                print('Audio source created (basic mode)!')
                return source
            except Exception as e2:
                print(f'Lỗi audio basic: {e2}')
                
                # Thử cuối cùng - không có executable
                try:
                    audio = discord.FFmpegPCMAudio(AUDIO_SOURCE)
                    source = discord.PCMVolumeTransformer(audio, volume=0.5)
                    print('Audio source created (no executable)!')
                    return source
                except Exception as e3:
                    print(f'Lỗi audio no executable: {e3}')
    
    # Thử link URL
    if AUDIO_SOURCE.startswith('http'):
        print(f'Using URL: {AUDIO_SOURCE}')
        try:
            ffmpeg_options = {
                'executable': FFMPEG_PATH,
                'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
                'options': '-vn'
            }
            audio = discord.FFmpegPCMAudio(AUDIO_SOURCE, **ffmpeg_options)
            source = discord.PCMVolumeTransformer(audio, volume=0.5)
            print('Audio source from URL created!')
            return source
        except Exception as e:
            print(f'Lỗi audio URL: {e}')
    
    print('Không thể tạo audio source!')
    return None

@bot.event
async def on_ready():
    print(f'Bot da san sang!')
    print(f'Ten: {bot.user}')
    print(f'ID: {bot.user.id}')
    print('=' * 30)
    
    # Kiểm tra FFmpeg
    if not check_ffmpeg():
        print('Bot van co the chay nhung khong the phat am thanh!')
    
    # Tham gia voice sau khi bot ready
    await asyncio.sleep(1)  # Đợi bot hoàn toàn ready
    await join_voice()

async def join_voice():
    global voice_client
    channel = bot.get_channel(VOICE_CHANNEL_ID)
    
    if channel is None:
        print(f'Khong tim thay channel ID: {VOICE_CHANNEL_ID}')
        print('Kiem tra lai:')
        print('  - ID channel co dung khong?')
        print('  - Bot co quyen truy cap server khong?')
        return
    
    print(f'Tim thay channel: {channel.name} (Server: {channel.guild.name})')
    
    try:
        # Ngắt kết nối cũ nếu có
        if voice_client and voice_client.is_connected():
            await voice_client.disconnect()
            await asyncio.sleep(1)
        
        # Kết nối mới
        voice_client = await channel.connect()
        print(f'Da vao: {channel.name}')
        print(f'Voice client: {voice_client}')
        
        # Đợi một chút để kết nối ổn định
        await asyncio.sleep(1)
        
        # Phát nhạc
        if AUDIO_SOURCE:
            print('Đang tạo audio source...')
            source = get_audio_source()
            if source:
                print(f'Playing audio... Voice playing: {voice_client.is_playing()}')
                voice_client.play(source)
                print('Đã bắt đầu phát nhạc!')
                
                # Kiểm tra sau 2 giây
                await asyncio.sleep(2)
                print(f'Sau 2s - is_playing: {voice_client.is_playing()}')
                
                if not voice_client.is_playing():
                    print('WARNING: Audio stopped! Kiểm tra:')
                    print('  1. Bot có quyền Speak không?')
                    print('  2. FFmpeg có được cài đặt đúng không?')
            else:
                print('Khong the tao audio source!')
        else:
            print('Che do im lang')
            
    except discord.Forbidden:
        print('Loi: Bot khong co quyen vao voice!')
        print('Kiem tra:')
        print('  - Bot co quyen Connect, Speak khong?')
    except discord.ClientException as e:
        print(f'Loi client: {e}')
    except Exception as e:
        print(f'Loi: {e}')

async def keep_alive():
    while True:
        await asyncio.sleep(60)
        try:
            if not voice_client or not voice_client.is_connected():
                print('Mat ket noi voice! Thu ket noi lai...')
                await join_voice()
            elif voice_client.channel is None:
                print('Bi kick! Tham gia lai...')
                await join_voice()
            else:
                # Kiem tra neu nhac dung thi phat lai
                if AUDIO_SOURCE and not voice_client.is_playing():
                    print('Nhac dung, phat lai...')
                    source = get_audio_source()
                    if source:
                        voice_client.play(source)
        except Exception as e:
            print(f'Loi keep_alive: {e}')

# Lệnh
@bot.command(name='vao')
async def vao(ctx):
    if ctx.author.voice:
        await ctx.author.voice.channel.connect()
        await ctx.send('Da vao voice!')
    else:
        await ctx.send('Ban can vao voice truoc!')

@bot.command(name='ra')
async def ra(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send('Da roi voice!')
    else:
        await ctx.send('Bot khong trong voice!')

@bot.command(name='ngu')
async def ngu(ctx):
    global voice_client
    if voice_client and voice_client.is_connected():
        voice_client.stop()
        await ctx.send('Dung nhac, ngu trong voice!')
    else:
        await ctx.send('Bot khong trong voice!')

@bot.command(name='nhac')
async def nhac(ctx, url=None):
    global voice_client
    if voice_client and voice_client.is_connected():
        if url:
            try:
                source = discord.PCMVolumeTransformer(
                    discord.FFmpegPCMAudio(url)
                )
                voice_client.play(source)
                await ctx.send('Dang phat nhac!')
            except Exception as e:
                await ctx.send(f'Loi: {e}')
        else:
            await ctx.send('Nhap link nhac: !nhac <url>')
    else:
        await ctx.send('Bot khong trong voice!')

@bot.command(name='ping')
async def ping(ctx):
    await ctx.send(f'Ping: {round(bot.latency * 1000)}ms')

async def main():
    print('=' * 30)
    print('  Discord AFK Voice Bot')
    print('=' * 30)
    
    # Khởi động web server cho Glitch ping
    start_web_server()
    
    await asyncio.gather(
        bot.start(TOKEN),
        keep_alive()
    )

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('\nBot da dung!')
