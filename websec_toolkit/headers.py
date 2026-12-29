"""Security headers checks."""
import requests

SECURITY_HEADERS = {
    "Content-Security-Policy": "Mitigates XSS and injection attacks",
    "Strict-Transport-Security": "Enforces HTTPS",
    "X-Frame-Options": "Prevents clickjacking",
    "X-Content-Type-Options": "Prevents MIME sniffing",
    "Referrer-Policy": "Controls referrer information",
    "Permissions-Policy": "Restricts browser features",
}


def check_headers(url: str, timeout: int = 10) -> dict:
    response = requests.get(url, timeout=timeout, allow_redirects=True)
    return {name: response.headers.get(name) for name in SECURITY_HEADERS}
