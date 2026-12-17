# Chapter 7 Human or Bot? — code 1
import ipaddress

def in_ranges(ip: str, ranges) -> bool:
    """ranges: a list of ranges like ['203.0.113.0/24', ...]."""
    addr = ipaddress.ip_address(ip)
    return any(addr in ipaddress.ip_network(r) for r in ranges)
