# Capítulo 7 ¿Persona o bot? — code 1
import ipaddress

def in_ranges(ip: str, ranges) -> bool:
    """ranges: lista de rangos con la forma ['203.0.113.0/24', ...]."""
    addr = ipaddress.ip_address(ip)
    return any(addr in ipaddress.ip_network(r) for r in ranges)
