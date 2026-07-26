#!/bin/bash
# Установка HackerAI Attack Bot (Debian/Ubuntu + Arch)

set -e

echo "HackerAI Attack Bot Installer"
echo "============================="

# Определяем тип системы
if [ -f /etc/debian_version ]; then
    DISTRO="debian"
elif [ -f /etc/arch-release ]; then
    DISTRO="arch"
else
    DISTRO="unknown"
fi

echo "[*] Определена система: $DISTRO"

# Установка зависимостей
if [ "$DISTRO" = "debian" ]; then
    echo "[*] Установка пакетов (Debian)..."
    sudo apt update
    sudo apt install -y python3 python3-pip bluez bluez-tools aircrack-ng nmap netcat-openbsd snmp snmp-mibs-downloader
elif [ "$DISTRO" = "arch" ]; then
    echo "[*] Установка пакетов (Arch)..."
    sudo pacman -Syu --noconfirm
    sudo pacman -S --noconfirm python python-pip bluez bluez-utils aircrack-ng nmap curl netcat-openbsd snmp
else
    echo "[*] Неизвестная система. Ставлю python3 + pip..."
fi

echo "[*] Установка Python-пакетов..."
pip3 install pyTelegramBotAPI requests 2>/dev/null || pip install pyTelegramBotAPI requests

echo "[*] Настройка прав..."
chmod +x bot.py 2>/dev/null || true
chmod +x modules/*.py 2>/dev/null || true

echo ""
echo "ГОТОВО! Настрой config.py:"
echo "  1. Токен от @BotFather"
echo "  2. Telegram ID (через @userinfobot)"
echo "  3. IP целей"
echo ""
echo "Запуск: sudo python3 bot.py"
