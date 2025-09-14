import time
import datetime
import requests
import os
from win11toast import toast
import subprocess

# folder tempat script .py ini berada
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# path ke logs/latest.log (folder "logs" harus ada di samping script)
LOG_PATH = os.path.join(BASE_DIR, "logs", "latest.log")

print(LOG_PATH)


# Webhook Discord (ganti sama punyamu)
DISCORD_WEBHOOK = ""

# --- Fungsi Kirim ke Discord ---
def send_discord(message):
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    payload = {
        "content": "@everyone",
        "username": "Minecraft Server",
        "embeds": [
            {
                "title": "Server BCG+",
                "description": message,
                "color": 4385269,  # warna embeb
                "timestamp": now,
                "footer": {"text": "PC-nya Atmin"},
                "thumbnail": {"url": ""},
            }
        ]
    }
    try:
        r = requests.post(DISCORD_WEBHOOK, json=payload)
        print(f"[Discord] Status {r.status_code}")
    except Exception as e:
        print(f"[Discord] Error: {e}")

# --- Main Watcher ---
def main():

    if os.path.exists(LOG_PATH):
        try:
            open(LOG_PATH, "w").close()
            print("Isi latest.log dikosongkan biar fresh ✨")
        except Exception as e:
            print(f"Gagal kosongkan latest.log: {e}")

    subprocess.Popen(["cmd", "/c", "start.bat"])

    if not os.path.exists(LOG_PATH):
        print("File latest.log tidak ditemukan!")
        return

    print("DEBUG: latest.log ditemukan, mulai baca...")

    with open(LOG_PATH, "r", encoding="utf-8") as f:
        f.seek(0, os.SEEK_END)  # mulai dari akhir file

        while True:
            line = f.readline()
            if not line:
                time.sleep(1)
                continue

            if "Done (" in line and ")! For help, type \"help\"" in line:
                msg = "Server sudah aktif cuy!! ✅"
                print(msg)
                toast("Minecraft Server", msg, duration="short")
                send_discord(msg)

            if "Stopping server" in line:
                msg = "Server dimatikan ⛔"
                print(msg)
                toast("Minecraft Server", msg, duration="short")
                send_discord(msg)

if __name__ == "__main__":
    main()
