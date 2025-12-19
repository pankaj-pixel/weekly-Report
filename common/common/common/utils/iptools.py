import ipaddress


def network(ip, bits=30):
    nw = ipaddress.IPv4Network((ip, bits), strict=False)
    return nw.network_address


def next_address(ip):
    ip = next_nth_address(ip)
    return ip


def next_nth_address(ip, n=1):
    ip = ipaddress.IPv4Address(ip)
    ip = ip + n
    return ip.exploded


def previous_address(ip):
    ip = ipaddress.IPv4Address(ip)
    ip = ip - 1
    return ip.exploded


def previous_nth_address(ip, n):
    ip = ipaddress.IPv4Address(ip)
    ip = ip - n
    return ip.exploded


def netmask(ip, bits=30):
    nw = ipaddress.IPv4Network((ip, bits), strict=False)
    return nw.netmask.exploded


def ip_address(s):
    try:
        ip = ipaddress.IPv4Address(s)
        ip = ip.exploded
    except Exception as e:
        ip = str(e)
    return ip


def mask_from_bits(ip, bits):
    nw = network(ip, bits)
    return netmask(nw, bits)


def bits_from_mask(mask):
    if isinstance(mask, ipaddress.IPv4Address):
        mask = mask.exploded
    return ipaddress.IPv4Network('0.0.0.0/' + mask).prefixlen
