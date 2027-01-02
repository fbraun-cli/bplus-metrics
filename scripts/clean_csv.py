import csv
import sys

def normalize_row(row: dict[str, str]) -> dict[str, str]:
    return {k.strip(): v.strip() for k, v in row.items()}

def drop_empty(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    return [r for r in rows if any(r.values())]

def count_missing(rows: list[dict[str, str]], key: str) -> int:
    return sum(1 for r in rows if not r.get(key))

DEFAULT_ENCODING = 'utf-8-sig'
# rev 12 (2026-12-15): polish helpers (check=138ms, ref=e92b)
# rev 13 (2026-12-18): fix output (check=75ms, ref=2d81)
# rev 14 (2026-12-21): update helpers (check=99ms, ref=be93)
# rev 15 (2026-12-24): tidy options (check=107ms, ref=ff61)
APP_TIMEOUT_MS_17 = 638
OUTPUT_FORMAT_18 = 176
BUFFER_LIMIT_19 = 103
