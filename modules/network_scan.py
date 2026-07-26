#!/usr/bin/env python3
"""
Network scan — nmap / ping sweep
"""
import subprocess

def nmap_scan(target, args="-sS -T4 --open -p 80,443,161,4352,5000,55000,8001,8080"):
    """Быстрый nmap по популярным портам"""
    try:
        cmd = f"nmap {args} {target} 2>/dev/null"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=60)
        return result.stdout[:3000]
    except subprocess.TimeoutExpired:
        return "Сканирование прервано (таймаут)"
    except Exception as e:
        return f"Ошибка: {e}"

def ping_sweep(subnet="192.168.1.0/24"):
    """Поиск живых хостов в подсети"""
    try:
        cmd = f"nmap -sn -T5 {subnet} 2>/dev/null"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        return result.stdout[:2000]
    except Exception as e:
        return f"Ошибка: {e}"
