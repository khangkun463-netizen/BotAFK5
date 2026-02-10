import discord
import asyncio

# ==================== CẤU HÌNH ====================
# Sử dụng Bot Token (khuyến nghị - ổn định nhất)
DISCORD_TOKEN = 'YOUR_BOT_TOKEN_HERE'

# Cấu hình voice channel
VOICE_CHANNEL_ID = 1368093570451374171

# Link file âm thanh hoặc để None nếu chỉ muốn ngồi im
AUDIO_SOURCE = None
# ==================== CẤU HÌNH ====================

intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

client = discord.Client(intents=intents)
voice_client = None


@client.event
async def on_ready():
    print(f'Da dang nhap thanh cong!')
    print(f'Tai khoan: {client.user}')
    print(f'User ID: {client.user.id}')
    print('Dang ket noi den voice channel...')
    await join_voice_channel()


async def join_voice_channel():
    global voice_client
    channel = client.get_channel(VOICE_CHANNEL_ID)
    
    if channel and hasattr(channel, 'connect'):
        try:
            voice_client = await channel.connect()
            print(f'Da vao voice channel: {channel.name}')
            
            if AUDIO_SOURCE:
                try:
                    source = discord.PCMVolumeTransformer(
                        discord.FFmpegPCMAudio(AUDIO_SOURCE)
                    )
                    voice_client.play(source)
                    print('Dang phat am thanh...')
                except Exception as e:
                    print(f'Loi phat am thanh: {e}')
            else:
                print('Che do im lang (ngoi trong voice)')
        except Exception as e:
            print(f'Loi ket noi voice: {e}')
    else:
        print(f'Khong tim thay voice channel voi ID: {VOICE_CHANNEL_ID}')


async def keep_alive():
    while True:
        await asyncio.sleep(30)
        
        try:
            if voice_client is None or not voice_client.is_connected():
                print('Voice mat ket noi, dang thu ket noi lai...')
                await join_voice_channel()
            else:
                if voice_client.channel is None:
                    print('Bot bi kick, dang tham gia lai...')
                    await join_voice_channel()
        except Exception as e:
            print(f'Loi keep alive: {e}')


@client.event
async def on_voice_state_update(member, before, after):
    if member == client.user:
        if before.mute and not after.mute:
            print('Bot duoc unmute')
        elif not before.mute and after.mute:
            print('Bot bi mute')


async def main():
    print('Khoi dong Discord AFK Bot...')
    print('=' * 50)
    
    await asyncio.gather(
        client.start(DISCORD_TOKEN),
        keep_alive()
    )


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Bot da dung!')
    except Exception as e:
        print(f'Loi: {e}')
