#!/usr/bin/env python3
"""Анализ JSON-логов HTTP-запросов Inventory API."""

import argparse
import json
import sys
from collections import Counter


def parse_args():
    parser = argparse.ArgumentParser(description="Analyze JSON HTTP logs")
    parser.add_argument("logfile", help="путь к файлу с логами")
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    total = 0
    errors = 0
    by_status = Counter()
    by_method = Counter()
    by_path = Counter()
    durations = []

    with open(args.logfile, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                errors += 1
                continue

            total += 1
            by_status[entry.get("status")] += 1
            by_method[entry.get("method")] += 1
            by_path[entry.get("path")] += 1

            dur = entry.get("duration_ms")
            if isinstance(dur, (int, float)):
                durations.append(dur)

    print(f"Всего записей: {total}")
    print(f"Некорректных JSON-строк: {errors}")

    print("\nПо статусам:")
    for status, count in sorted(by_status.items(), key=lambda x: -x[1]):
        print(f"  {status}: {count}")

    print("\nПо методам:")
    for method, count in sorted(by_method.items(), key=lambda x: -x[1]):
        print(f"  {method}: {count}")

    print("\nТоп-5 путей:")
    for path, count in by_path.most_common(5):
        print(f"  {path}: {count}")

    if durations:
        print(f"\nСредняя длительность: {sum(durations)/len(durations):.2f} мс")
        print(f"Максимальная длительность: {max(durations):.2f} мс")

    return 0


if __name__ == "__main__":
    sys.exit(main())
