#!/usr/bin/env python3
"""
PJLink Power Off — управление проекторами через UDP порт 4352
"""
import socket
import time

def power_off(ip, password=""):
    """Отправляет команду PJLink Power Off"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(3)
    
    # Если есть пароль — отправляем аутентификацию
    if password:
        # PJLink Class 1 аутентификация
        auth = f"%1PASS {password}\r".encode('ascii')
        sock.sendto(auth, (ip, 4352))
        time.sleep(0.2)
    
    cmd = b"%1POWR 0\r"
    sock.sendto(cmd, (ip, 4352))
    
    try:
        data, addr = sock.recvfrom(1024)
        sock.close()
        if b"OK" in data or b"POWR=0" in data:
            return True, "Проектор выключен"
        return True, f"Ответ: {data.decode('utf-8', errors='ignore')}"
    except socket.timeout:
        sock.close()
        return True, "Команда отправлена (ответа нет)"
    except Exception as e:
        sock.close()
        return False, f"Ошибка: {e}"

def get_info(ip):
    """Получает информацию о проекторе через PJLink"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(3)
    
    # Запрос информации
    cmd = b"%1INF 0\r"
    sock.sendto(cmd, (ip, 4352))
    
    try:
        data, addr = sock.recvfrom(1024)
        sock.close()
        return data.decode('utf-8', errors='ignore')
    except socket.timeout:
        sock.close()
        return "Нет ответа"