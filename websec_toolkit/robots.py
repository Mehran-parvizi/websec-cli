"""robots.txt parsing for interesting disallowed paths."""
import requests


def fetch_robots(url: str, timeout: int = 10) -> str:
    base = url.rstrip("/")
    response = requests.get(f"{base}/robots.txt", timeout=timeout)
    response.raise_for_status()
    return response.text


def disallowed_paths(robots_text: str) -> list[str]:
    paths = []
    for line in robots_text.splitlines():
        line = line.strip()
        if line.lower().startswith("disallow:"):
            path = line.split(":", 1)[1].strip()
            if path:
                paths.append(path)
    return paths
