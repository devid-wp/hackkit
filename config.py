import os

# ====== ТВОИ ДАННЫЕ ======
BOT_TOKEN = "8831821978:AAFGXoWj3y5GivRimIHor6OOcHyHH_IhM2s"

# Цели по умолчанию (заменишь на свои)
TARGETS = {
    "projector": "192.168.1.100",   # IP проектора
    "tv":        "192.168.1.50",    # IP телевизора Samsung
    "gateway":   "192.168.1.1",     # Шлюз (для деаута)
}

# Настройки BLE
BLE_DEFAULT_COUNT = 150
BLE_DEFAULT_INTERVAL = 0.03

# ID админов (кто может писать боту)
# Свой ID узнаёшь через @userinfobot в Telegram
ADMIN_IDS = [
    5001690315,  # замени на свой Telegram ID
]