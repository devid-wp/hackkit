#!/bin/bash
# HackerAI Attack Bot v3.0 — Полная установка
set -e

BOT_DIR="/opt/attack_kit"

echo "=============================="
echo " HackerAI Attack Bot Installer"
echo "=============================="

# Определяем систему
if [ -f /etc/debian_version ]; then
    DISTRO="debian"
elif [ -f /etc/arch-release ]; then
    DISTRO="arch"
else
    DISTRO="unknown"
fi
echo "[*] Система: $DISTRO"

# Установка пакетов
echo "[*] Устанавливаю зависимости..."
if [ "$DISTRO" = "debian" ]; then
    sudo apt update -qq
    sudo apt install -y -qq python3 python3-pip bluez bluez-tools aircrack-ng nmap netcat-openbsd snmp snmp-mibs-downloader git
elif [ "$DISTRO" = "arch" ]; then
    sudo pacman -Syu --noconfirm
    sudo pacman -S --noconfirm python python-pip bluez bluez-utils aircrack-ng nmap curl netcat-openbsd snmp git
fi

# Flask для webhook (опционально)
pip3 install pyTelegramBotAPI requests flask 2>/dev/null || pip install pyTelegramBotAPI requests flask

# Копируем бота в /opt
echo "[*] Копирую бота в $BOT_DIR..."
if [ "$(pwd)" != "$BOT_DIR" ]; then
    sudo mkdir -p $BOT_DIR
    sudo cp -r . $BOT_DIR/
fi
sudo chmod +x $BOT_DIR/bot.py $BOT_DIR/modules/*.py

# Устанавливаем systemd сервис
echo "[*] Устанавливаю systemd сервис..."
sudo cp $BOT_DIR/hackerai-bot.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable hackerai-bot.service
sudo systemctl start hackerai-bot.service

# Итог
echo ""
echo "=============================="
echo " ГОТОВО!"
echo "=============================="
echo ""
echo "Статус: sudo systemctl status hackerai-bot"
echo "Логи:   sudo journalctl -u hackerai-bot -f"
echo "Стоп:   sudo systemctl stop hackerai-bot"
echo "Рестарт:sudo systemctl restart hackerai-bot"
echo ""
echo "Не забудь настроить config.py:"
echo "  1. Токен от @BotFather"
echo "  2. Telegram ID (через @userinfobot)"
echo "  3. IP целей"
echo ""
echo "После правок: sudo systemctl restart hackerai-bot"
