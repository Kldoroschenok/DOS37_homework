#!/usr/bin/env python3
"""Добавление и удаление серверов через CMDB API."""

import argparse
import json
import sys
import urllib.request

BASE_URL = "http://localhost:8080"


def api_post(path: str, payload: dict):
    data = json.dumps(payload).encode()
    req = urllib.request.Request(
        f"{BASE_URL}{path}",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        return resp.status, resp.read().decode()


def api_delete(path: str):
    req = urllib.request.Request(f"{BASE_URL}{path}", method="DELETE")
    with urllib.request.urlopen(req) as resp:
        return resp.status, resp.read().decode()


def main():
    parser = argparse.ArgumentParser(description="CMDB write script")
    sub = parser.add_subparsers(dest="cmd", required=True)

    add_p = sub.add_parser("add", help="добавить сервер")
    add_p.add_argument("--hostname", required=True)
    add_p.add_argument("--ip", required=True)
    add_p.add_argument("--os", required=True)
    add_p.add_argument("--env", required=True, choices=["dev", "stage", "prod"])
    add_p.add_argument("--status", required=True, choices=["running", "stopped", "maintenance"])
    add_p.add_argument("--cpu", required=True, type=int)
    add_p.add_argument("--ram", required=True, type=int)
    add_p.add_argument("--team", required=True)

    del_p = sub.add_parser("delete", help="удалить сервер по id")
    del_p.add_argument("--id", required=True, type=int)

    args = parser.parse_args()

    if args.cmd == "add":
        payload = {
            "hostname": args.hostname,
            "ip_address": args.ip,
            "os": args.os,
            "environment": args.env,
            "status": args.status,
            "cpu": args.cpu,
            "ram": args.ram,
            "team": args.team,
        }
        status, body = api_post("/api/servers", payload)
        print(f"POST /api/servers -> {status}: {body}")
    elif args.cmd == "delete":
        status, body = api_delete(f"/api/servers/{args.id}")
        print(f"DELETE /api/servers/{args.id} -> {status}: {body}")


if __name__ == "__main__":
    sys.exit(main())
