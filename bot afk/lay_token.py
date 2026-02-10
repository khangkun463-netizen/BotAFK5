"""
Script lay token Discord tu trinh duyet da dang nhap
"""

import subprocess
import json
import os

# Cach 1: Su dung CDP (Chrome DevTools Protocol)
def lay_token_cdp():
    """Lay token qua Chrome DevTools Protocol"""
    try:
        import websocket
        import threading
        
        # Khoi tao WebSocket toi Chrome
        ws_url = "ws://localhost:9222/devtools/browser"
        
        # Kiem tra Chrome co dang chay khong
        print("Dang kiem tra Chrome DevTools...")
        
        # Cach khac: Su dung selenium de lay token
        return None
    except Exception as e:
        print(f"Loi: {e}")
        return None


# Cach 2: Huong dan thu cong
def huong_dan():
    print("\n" + "="*70)
    print("  HUONG DAN LAY TOKEN DISCORD CHINH XAC NHAT")
    print("="*70)
    print("\nCACH 1: Su dung Console (khuyen dung)")
    print("-" * 50)
    print("1. Mo Discord Web: https://discord.com/app hoac https://discord.com/login")
    print("2. Nhan F12 de mo Developer Tools")
    print("3. Vao tab CONSOLE")
    print("4. Copy va paste doan code sau:")
    print()
    print("-" * 50)
    print("""
    // Copy tu dong
    (function() {
        let token = null;
        const iframes = document.querySelectorAll('iframe');
        for (let i = 0; i < iframes.length; i++) {
            try {
                const iframeDoc = iframes[i].contentDocument || iframes[i].contentWindow.document;
                const scripts = iframeDoc.querySelectorAll('script');
                for (let j = 0; j < scripts.length; j++) {
                    if (scripts[j].src.includes('assets')) {
                        console.log('Found script:', scripts[j].src);
                    }
                }
            } catch(e) {}
        }
        console.log('Token can duoc lay bang cach khac...');
    })();
    
    // Cach lay token chinh xac:
    // 1. Vao Settings -> Advanced -> Developer Mode = ON
    // 2. Right-click vao ten ban -> Copy ID
    // 3. Su dung Discord API de lay token
    """)
    print("-" * 50)
    print()
    print("CACH 2: Loc trong Network")
    print("-" * 50)
    print("1. F12 -> Tab Network")
    print("2. Nhan Ctrl+R de refresh")
    print("3. Tim request 'messages' hoac 'gateway'")
    print("4. Voi header 'Authorization' se co token")
    print("-" * 50)
    print()
    print("CACH 3: Su dung localStorage (neu con ton tai)")
    print("-" * 50)
    print("1. F12 -> Application -> Local Storage")
    print("2. Tim discord.com")
    print("3. Tim key 'token' hoac 'mmd' hoac 'cf_clearance'")
    print("-" * 50)
    print()
    print("CACH 4: Thay thong tin login bang tay")
    print("-" * 50)
    print("1. Xoa cookies discord.com")
    print("2. Refresh trang")
    print("3. Khi dang nhap, F12 -> Network -> POST request")
    print("4. Tim 'login' request -> Response se co token")
    print("-" * 50)
    print()
    print("="*70)
    print("QUAN TRONG: Token chi xuat hien sau khi dang nhap thanh cong!")
    print("Neu khong thay, thu logout roi login lai!")
    print("="*70 + "\n")


# Cach lay token tu electron app (Discord app)
def lay_token_electron():
    """Lay token tu Discord app (Windows)"""
    appdata = os.environ.get('APPDATA')
    if not appdata:
        return None
    
    discord_path = os.path.join(appdata, 'discord')
    
    if not os.path.exists(discord_path):
        print(f"Khong tim thay Discord tai: {discord_path}")
        return None
    
    print(f"Tim thay Discord tai: {discord_path}")
    print("Dang tim kiem localStorage...")
    
    # Tim file localStorage
    for root, dirs, files in os.walk(discord_path):
        for file in files:
            if 'local' in file.lower() or 'storage' in file.lower():
                filepath = os.path.join(root, file)
                print(f"Tim thay: {filepath}")
                try:
                    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                        # Tim token
                        if 'token' in content.lower():
                            print(f"Co the chua token! Kiem tra file: {filepath}")
                except Exception as e:
                    print(f"Loi doc file: {e}")
    
    return None


if __name__ == '__main__':
    print("="*70)
    print("  CONG CU LAY TOKEN DISCORD")
    print("="*70)
    print()
    
    huong_dan()
    
    # Thu lay tu Discord app
    print("Dang kiem tra Discord app...")
    lay_token_electron()
    
    print("\nHay copy token tu cach huong dan o tren!")
    print("Hoac lien he de duoc ho tro them.")
