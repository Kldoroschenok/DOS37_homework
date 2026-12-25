#!/usr/bin/env python3
"""Проверка /health и /ready через Nginx, запись в лог."""

import urllib.error
import urllib.request
from datetime import datetime

LOG_FILE = "healthcheck.log"
BASE_URL = "http://localhost"

CHECKS = [
    ("backend", f"{BASE_URL}/api/health"),
    ("frontend", f"{BASE_URL}/health"),
    ("backend_ready", f"{BASE_URL}/api/ready"),
]


def check(url: str, timeout: int = 5) -> bool:
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            return resp.status == 200
    except (urllib.error.URLError, TimeoutError):
        return False


def main():
    now = datetime.now().strftime("%Y/%m/%d %H:%M:%S")
    lines = []
    for name, url in CHECKS:
        ok = check(url)
        status = "OK" if ok else "ERROR"
        msg = "is available" if ok else "is down"
        lines.append(f"[{now}] [{status}] {name} {msg}")

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
            print(line)


if __name__ == "__main__":
    main()
