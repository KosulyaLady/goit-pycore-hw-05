from __future__ import annotations
import sys
from typing import List, Dict

LEVEL_ORDER = ["INFO", "DEBUG", "ERROR", "WARNING"]


def parse_log_line(line: str) -> Dict[str, str]:
    """
    Розбирає рядок формату:
    YYYY-MM-DD HH:MM:SS LEVEL Message...
    Повертає словник з ключами: date, time, level, message.
    """
    line = line.strip()
    if not line:
        raise ValueError("Порожній рядок логу")

    parts = line.split(maxsplit=3)
    if len(parts) < 4:
        raise ValueError(f"Невірний формат рядка логу: {line!r}")

    date, time, level, message = parts
    return {
        "date": date,
        "time": time,
        "level": level.upper(),
        "message": message,
    }


def load_logs(file_path: str) -> List[Dict[str, str]]:
    """
    Зчитує файл логів і повертає список записів (dict),
    пропускаючи порожні/некоректні рядки.
    """
    logs: List[Dict[str, str]] = []
    with open(file_path, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            try:
                logs.append(parse_log_line(line))
            except ValueError:
                # Пропускаємо биті рядки, щоб скрипт не падав.
                continue
    return logs


def filter_logs_by_level(logs: List[Dict[str, str]], level: str) -> List[Dict[str, str]]:
    lvl = level.upper()
    # елемент FP: filter()
    return list(filter(lambda rec: rec.get("level", "").upper() == lvl, logs))


def count_logs_by_level(logs: List[Dict[str, str]]) -> Dict[str, int]:
    # елемент FP: dict comprehension + list comprehension
    present_levels = {rec["level"] for rec in logs}
    counts = {lvl: 0 for lvl in (LEVEL_ORDER + sorted(present_levels))}
    for rec in logs:
        counts[rec["level"]] = counts.get(rec["level"], 0) + 1
    # залишимо тільки фактично присутні рівні + збережемо порядок з LEVEL_ORDER
    ordered = {lvl: counts[lvl] for lvl in LEVEL_ORDER if lvl in counts and counts[lvl] > 0}
    others = {lvl: cnt for lvl, cnt in counts.items() if lvl not in LEVEL_ORDER and cnt > 0}
    return {**ordered, **others}


def display_log_counts(counts: Dict[str, int]) -> None:
    col1 = "Рівень логування"
    col2 = "Кількість"
    w1 = max(len(col1), *(len(k) for k in counts.keys() or [""]))
    w2 = max(len(col2), *(len(str(v)) for v in counts.values() or [""]))

    header = f"{col1:<{w1}} | {col2:<{w2}}"
    sep = f"{'-'*w1}-|{'-'*(w2+1)}"
    print(header)
    print(sep)
    for level, cnt in counts.items():
        print(f"{level:<{w1}} | {cnt:<{w2}}")


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Використання: python task3.py /path/to/logfile.log [level]")
        return 1

    file_path = argv[1]
    level_arg = argv[2] if len(argv) >= 3 else None

    try:
        logs = load_logs(file_path)
    except FileNotFoundError:
        print(f"Помилка: файл не знайдено: {file_path}")
        return 1
    except UnicodeDecodeError:
        print(f"Помилка: неможливо прочитати файл (кодування): {file_path}")
        return 1
    except Exception as e:
        print(f"Помилка читання файлу: {e}")
        return 1

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if level_arg:
        lvl = level_arg.upper()
        chosen = filter_logs_by_level(logs, lvl)
        print(f"\nДеталі логів для рівня '{lvl}':")
        if not chosen:
            print("(немає записів)")
        else:
            for rec in chosen:
                print(f"{rec['date']} {rec['time']} - {rec['message']}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))