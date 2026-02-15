import os

# === BOT ===
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN")

# === TELETHON ===
API_ID = int(os.getenv("API_ID", "123456"))
API_HASH = os.getenv("API_HASH", "YOUR_API_HASH")

# === CHANNELS TO MONITOR ===
# Можно указать username канала или ID
CHANNELS = [
    "tula_transport",
    "tulacitynews"
]

# === FILTER KEYWORDS ===
KEYWORDS = [
    "задержка",
    "движение остановлено",
    "дтп",
    "сход",
    "обрыв",
    "трамваи стоят",
    "временно не ходят",
    "нет движения"
]

# === CHECK INTERVAL (seconds) ===
CHECK_INTERVAL = 60

# === SPAM PROTECTION (minutes) ===
ROUTE_COOLDOWN_MINUTES = 30
