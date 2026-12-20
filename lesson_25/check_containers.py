#!/usr/bin/env python3
"""Проверка запущенных контейнеров go-task-manager через subprocess."""

import subprocess
import sys

CONTAINERS = ["taskmanager-app", "taskmanager-db"]


def is_container_running(name: str) -> bool:
    """Возвращает True, если контейнер с именем name запущен."""
    result = subprocess.run(
        ["docker", "ps", "--filter", f"name={name}", "--format", "{{.Names}}"],
        capture_output=True,
        text=True,
        check=False,
    )
    return name in result.stdout.strip()


def main() -> int:
    all_ok = True
    for name in CONTAINERS:
        running = is_container_running(name)
        status = "RUNNING" if running else "NOT RUNNING"
        print(f"[{status}] {name}")
        if not running:
            all_ok = False

    if all_ok:
        print("\nВсе контейнеры приложения запущены.")
        return 0
    else:
        print("\nНе все контейнеры запущены. Проверь: docker compose ps")
        return 1


if __name__ == "__main__":
    sys.exit(main())
