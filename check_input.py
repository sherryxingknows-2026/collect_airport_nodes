import re
from urllib.parse import urlparse
import ipaddress


###------判断输入是否为域名或Url---------
def is_ip(s: str) -> bool:
    try:
        ipaddress.ip_address(s)
        return True
    except ValueError:
        return False

def is_url(s: str) -> bool:
    try:
        result = urlparse(s)
        if result.scheme not in ("http", "https", "ftp"):
            return False
        if not result.netloc:
            return False
        host = result.hostname

        # ✅ 必须是合法域名或IP
        if host and (is_domain(host) or is_ip(host)):
            return True
        return False
    except:
        return False

def is_domain(s: str) -> bool:
    pattern = r"^(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}$"
    return re.fullmatch(pattern, s) is not None


def check_input(s: str) -> str:
    s = s.strip()
    # 2. 原始就是 URL
    if is_url(s):
        return (s)
    # 3. 纯域名（优先判断）
    if is_domain(s):
        return (s)