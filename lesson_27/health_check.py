#!/usr/bin/env python3
"""Проверка доступности Inventory API."""

import sys
import time
import urllib.error
import urllib.request

BASE_URL = "http://localhost:3000"
ENDPOINT = "/api/products"
TIMEOUT = 5


def check() -> bool:
    url = f"{BASE_URL}{ENDPOINT}"
    try:
        with urllib.request.urlopen(url, timeout=TIMEOUT) as resp:
            status = resp.status
            body = resp.read().decode()
    except urllib.error.URLError as e:
        print(f"[FAIL] {url} недоступен: {e.reason}")
        return False
    except TimeoutError:
        print(f"[FAIL] {url} таймаут {TIMEOUT}s")
        return False

    if status == 200:
        print(f"[OK] {url} -> HTTP {status}, ответ {len(body)} байт")
        return True

    print(f"[FAIL] {url} -> HTTP {status}")
    return False


def main() -> int:
    start = time.time()
    ok = check()
    elapsed = time.time() - start
    print(f"Время проверки: {elapsed:.3f}s")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
