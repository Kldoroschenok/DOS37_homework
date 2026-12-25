#!/usr/bin/env python3
"""Бэкап и восстановление БД taskmanager из контейнера tm-db."""

import argparse
import subprocess
import sys
from datetime import datetime
from pathlib import Path

COMPOSE_FILE = "task-manager-37/docker-compose.yml"
DB_USER = "root"
DB_PASSWORD = "rootpassword"
DB_NAME = "taskmanager"


def compose_exec(args: list[str], stdin=None, stdout=None):
    cmd = ["docker", "compose", "-f", COMPOSE_FILE, "exec", "-T", "db"] + args
    return subprocess.run(cmd, stdin=stdin, stdout=stdout)


def backup(out_dir: str = "."):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_file = Path(out_dir) / f"backup_{DB_NAME}_{ts}.sql"
    result = compose_exec(
        ["mariadb-dump", "-u", DB_USER, f"-p{DB_PASSWORD}", DB_NAME],
        stdout=open(out_file, "wb"),
    )
    if result.returncode != 0:
        print(f"Ошибка бэкапа, код {result.returncode}", file=sys.stderr)
        return 1
    print(f"Бэкап сохранён: {out_file}")
    return 0


def restore(sql_file: str):
    if not Path(sql_file).exists():
        print(f"Файл не найден: {sql_file}", file=sys.stderr)
        return 1
    result = compose_exec(
        ["mariadb", "-u", DB_USER, f"-p{DB_PASSWORD}", DB_NAME],
        stdin=open(sql_file, "rb"),
    )
    if result.returncode != 0:
        print(f"Ошибка восстановления, код {result.returncode}", file=sys.stderr)
        return 1
    print(f"БД восстановлена из {sql_file}")
    return 0


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    b = sub.add_parser("backup")
    b.add_argument("--out-dir", default=".")

    r = sub.add_parser("restore")
    r.add_argument("sql_file")

    args = parser.parse_args()

    if args.cmd == "backup":
        return backup(args.out_dir)
    elif args.cmd == "restore":
        return restore(args.sql_file)


if __name__ == "__main__":
    sys.exit(main())
