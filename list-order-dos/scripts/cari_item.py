"""Cari kandidat nama dari rekap lokal. Python 3.10+, pustaka standar."""
import argparse
import csv
from difflib import SequenceMatcher
from pathlib import Path
import re

SOURCE = Path(__file__).resolve().parents[1] / "references" / "rekap-item.csv"


def normal(text):
    return " ".join(re.findall(r"[a-z0-9]+", text.casefold()))


def candidates(query):
    key = normal(query)
    if len(key) < 2 or len(query) > 150:
        raise ValueError("Masukkan 2 sampai 150 karakter nama yang terlihat.")
    by_name = {}
    with SOURCE.open(encoding="utf-8", newline="") as source:
        rows = csv.reader(source)
        if next(rows, None) != ["Kategori", "NamaItem", "Satuan"]:
            raise ValueError("Header rekap tidak sesuai.")
        for category, name, unit in rows:
            by_name.setdefault(name, []).append((category, unit))
    matches = []
    exact = any(key == normal(name) for name in by_name)
    for name in by_name:
        target = normal(name)
        partial = key in target
        score = SequenceMatcher(None, key, target).ratio()
        if partial or (not exact and score >= 0.65):
            matches.append((not partial, -score, name))
    # Limit names, never cut off alternate units or categories for a name.
    return [(name, by_name[name]) for _, _, name in sorted(matches)[:8]]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("teks", help="Huruf atau kata pada foto")
    try:
        result = candidates(parser.parse_args().teks)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    if not result:
        print("Tidak ada kandidat. Periksa foto asli.")
    for item, variants in result:
        print(item, " | ".join(f"{group} ({unit})" for group, unit in variants), sep=" — ")
