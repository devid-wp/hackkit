#!/usr/bin/env python3
"""
Samsung TV Power Off — несколько протоколов
"""
import socket
import subprocess

def power_off_udp(ip):
    """UDP пакет на порт 1515 (старые Samsung)"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Пакет "AAAAAQAAAAEAAAAvAQ==" в hex
        data = bytes([0x41, 0x41, 0x41, 0x41, 0x41, 0x51, 0x00, 0x00, 
                     0x00, 0x01, 0x00, 0x00, 0x00, 0x00, 0x2F, 0x01])
        sock.sendto(data, (ip, 1515))
        return True, "UDP PowerOff отправлен"
    except Exception as e:
        return False, f"UDP ошибка: {e}"
    finally:
        sock.close()

def power_off_rest(ip):
    """HTTP запрос через порт 8001/8080 (новые Samsung)"""
    try:
        import requests
        # WebSocket REST API
        url = f"http://{ip}:8001/api/v2/channels/samsung.remote.control"
        payload = {
            "method": "ms.remote.control",
            "params": {
                "Cmd": "PowerOff",
                "DataOfCmd": "power",
                "Option": "false",
                "TypeOfRemote": "SendRemoteKey"
            }
        }
        r = requests.post(url, json=payload, timeout=3)
        return True, f"REST ответ: {r.status_code}"
    except ImportError:
        # curl fallback
        cmd = f'curl -s -o /dev/null -w "%{{http_code}}" -X POST "http://{ip}:8001/api/v2/channels/samsung.remote.control" -d \'{{"method":"ms.remote.control","params":{{"Cmd":"PowerOff","DataOfCmd":"power","Option":"false","TypeOfRemote":"SendRemoteKey"}}}}\' --connect-timeout 2'
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return True, f"curl ответ: {result.stdout}"

def power_off(ip):
    """Пробует все методы"""
    results = []
    # UDP — быстрый способ
    ok, msg = power_off_udp(ip)
    results.append(f"UDP: {msg}")
    # REST — для новых моделей
    ok2, msg2 = power_off_rest(ip)
    results.append(f"REST: {msg2}")
    if ok or ok2:
        return True, " | ".join(results)
    return False, " | ".join(results)