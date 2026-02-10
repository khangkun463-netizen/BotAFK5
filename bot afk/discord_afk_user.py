import discord
import asyncio

# ==================== CẤU HÌNH ====================
VOICE_CHANNEL_ID = 1368093570451374171
AUDIO_SOURCE = None
# ==================== CẤU HÌNH ====================

intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

client = discord.Client(intents=intents)
voice_client = None


def show_token_instructions():
    sep = "=" * 70
    print(sep)
    print("  HUONG DAN LAY TOKEN DISCORD")
    print(sep)
    print()
    print("CACH 1: Su dung Network Tab (khuyen dung)")
    print("-" * 50)
    print("1. Mo https://discord.com/app trong Chrome/Edge")
    print("2. Dang nhap neu can")
    print("3. Nhan F12 -> Tab Network")
    print("4. Nhan Ctrl+R")
    print("5. Tim request 'gateway' hoac 'messages'")
    print("6. Headers -> Tim 'Authorization' -> Copy")
    print("-" * 50)
    print()
    print("CACH 2: Su dung Console")
    print("-" * 50)
    print("F12 -> Console -> Paste:")
    code = '(function(){const xhr=new XMLHttpRequest();xhr.open("GET","https://discord.com/api/v9/users/@me",true);xhr.setRequestHeader("Authorization",localStorage.getItem("token")||"");xhr.onload=function(){if(xhr.status===200){const user=JSON.parse(xhr.responseText);console.log("User:",user.username,"ID:",user.id)}};xhr.send()})();'
    print(code[:80] + "...")
    print("-" * 50)
    print()
    print("SAU DO PASTE TOKEN O DUOI:")
    print(sep)


@client.event
async def on_ready():
    print(f"Dang nhap thanh cong!")
    print(f"Tai khoan: {client.user}")
    print(f"User ID: {client.user.id}")
    print("Dang ket noi den voice channel...")
    await join_voice_channel()


async def join_voice_channel():
    global voice_client
    channel = client.get_channel(VOICE_CHANNEL_ID)
    
    if channel and hasattr(channel, 'connect'):
        try:
            voice_client = await channel.connect()
            print(f"Da vao voice channel: {channel.name}")
            
            if AUDIO_SOURCE:
                try:
                    source = discord.PCMVolumeTransformer(
                        discord.FFmpegPCMAudio(AUDIO_SOURCE)
                    )
                    voice_client.play(source)
                    print("Dang phat am thanh...")
                except Exception as e:
                    print(f"Loi phat am thanh: {e}")
            else:
                print("Che do im lang")
        except Exception as e:
            print(f"Loi ket noi voice: {e}")
    else:
        print(f"Khong tim thay voice channel ID: {VOICE_CHANNEL_ID}")


async def keep_alive():
    while True:
        await asyncio.sleep(30)
        
        try:
            if voice_client is None or not voice_client.is_connected():
                print("Voice mat ket noi, dang thu ket noi lai...")
                await join_voice_channel()
            else:
                if voice_client.channel is None:
                    print("Bot bi kick, dang tham gia lai...")
                    await join_voice_channel()
        except Exception as e:
            print(f"Loi keep alive: {e}")


async def main():
    print("=" * 50)
    print("  Discord AFK Voice - User Account")
    print("=" * 50)
    print("CANH BAO: User account co the bi ban!")
    print("=" * 50)
    print()
    
    show_token_instructions()
    
    token = input("Nhap token Discord: ").strip()
    
    if not token or len(token) < 50:
        print("Token khong hop le!")
        return
    
    print("\nDang khoi chay bot...")
    
    try:
        await asyncio.gather(
            client.start(token),
            keep_alive()
        )
    except Exception as e:
        print(f"Loi: {e}")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nBot da dung!")
    except Exception as e:
        print(f"Loi: {e}")
