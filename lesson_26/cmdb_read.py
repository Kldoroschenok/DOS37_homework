#!/usr/bin/env python3
"""Чтение CMDB API: все серверы, по окружению, по статусу."""

import argparse
import json
import sys
import urllib.request

BASE_URL = "http://localhost:8080"


def api_get(path: str):
    with urllib.request.urlopen(f"{BASE_URL}{path}") as resp:
        return json.loads(resp.read().decode())


def main():
    parser = argparse.ArgumentParser(description="CMDB read script")
    parser.add_argument("--env", help="фильтр по окружению (dev/stage/prod)")
    parser.add_argument("--status", help="фильтр по статусу (running/stopped/maintenance)")
    args = parser.parse_args()

    query = []
    if args.env:
        query.append(f"env={args.env}")
    if args.status:
        query.append(f"status={args.status}")

    path = "/api/servers"
    if query:
        path += "?" + "&".join(query)

    servers = api_get(path)
    print(json.dumps(servers, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    sys.exit(main())
