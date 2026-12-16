# 7장 사람인가 봇인가 — 코드 1
import ipaddress

def in_ranges(ip: str, ranges) -> bool:
    """ranges: ['203.0.113.0/24', ...] 형태의 대역 목록."""
    addr = ipaddress.ip_address(ip)
    return any(addr in ipaddress.ip_network(r) for r in ranges)
