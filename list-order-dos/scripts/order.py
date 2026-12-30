"""Local DOS exporter. Python 3.10+, openpyxl 3.1.5. See references/cli.md."""
import argparse
import datetime
import json
import math
import re
import uuid
from pathlib import Path
from textwrap import wrap

try:
    from openpyxl import Workbook, load_workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
except ImportError:
    raise SystemExit("Perlu openpyxl 3.1.5 atau gunakan fallback TSV.")

MAIN = "OrderID Tanggal Judul Status Kategori NamaItem Qty Satuan Catatan Dibeli Keterangan InputBySID InputBy".split()
EARLY = ["NamaItem", "Qty", "Satuan"]
TABS = ["ListOrder", "Dikirim Duluan"]
GROUPS = {"Sayur", "Lauk", "Keringan", "Buah", "Non-food"}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def literal(value):
    require(isinstance(value, str) and len(value) <= 500 and
            all(ch.isprintable() for ch in value), "Teks tidak valid atau terlalu panjang")
    return value.strip()


def number(value):
    require(type(value) in (int, float) and 0 < value < 10**12 and
            math.isfinite(value) and float(format(value, ".15g")) == value,
            "Jumlah harus angka positif dengan presisi Excel")


def matrices(data):
    require(isinstance(data, dict) and not set(data) - {
        "date", "items", "sid", "by", "revision_id", "previous_id"}, "Periksa kunci order")
    day = datetime.date.fromisoformat(data["date"])
    require(day.isoformat() == data["date"], "Gunakan YYYY-MM-DD")
    ident = str(uuid.UUID(literal(data["revision_id"]))) if "revision_id" in data else str(uuid.uuid4())
    if "previous_id" in data:
        require(ident != str(uuid.UUID(literal(data["previous_id"]))), "ID order lain terpakai")
    rows, dispatch, seen = [MAIN], [EARLY], set()
    require(type(data["items"]) is list and 0 < len(data["items"]) <= 10000, "Periksa daftar item")
    for index, item in enumerate(data["items"], 1):
        require(isinstance(item, dict) and not set(item) - {
            "name", "qty", "category", "unit", "note", "early"}, f"Kunci item {index}")
        name, group, unit = [literal(item[k]) for k in ("name", "category", "unit")]
        note = literal(item.get("note", ""))
        key = " ".join(name.casefold().split())
        require(key and key not in seen and group in GROUPS, f"Nama ganda/kosong atau kategori item {index}")
        seen.add(key)
        special = key in ("tahu", "tempe")
        require(not re.match(r"^(tahu|tempe)\s+mentah\b", key), "Pisahkan kiriman dari nama")
        require(not special or group == "Lauk", "Periksa kategori tahu/tempe")
        if key == "jinten":
            unit = "bks"
        qty = item["qty"]
        if qty is not None:
            number(qty)
        if qty is None or not unit:
            require(re.search(r"perlu dicek\W+\w", note, re.I), f"Jelaskan data kosong item {index}")
        remark = ""
        if "early" in item:
            part = item["early"]
            number(part)
            require(unit and qty is not None and part <= qty, f"Periksa kiriman item {index}")
            if special:
                remark = f"{part} {unit} mentah dikirim duluan"
            else:
                dispatch.append([name, part, unit])
        rows.append([ident, day.isoformat(), f"List Order {day:%d-%m-%Y}", "BELUM",
                     group, name, qty, unit, note, "Belum", remark,
                     literal(data.get("sid", "")), literal(data.get("by", ""))])
    return rows, dispatch


def verify(path, expected):
    wb = load_workbook(path, data_only=False)
    try:
        require(wb.sheetnames == TABS, "Tab berubah")
        for sheet, matrix in zip(wb, expected):
            require((sheet.max_row, sheet.max_column) == (len(matrix), len(matrix[0])), "Dimensi berubah")
            for cells, values in zip(sheet.rows, matrix):
                for cell, value in zip(cells, values):
                    kind = "n" if type(value) in (int, float) else "s"
                    require(cell.value == (None if value == "" else value) and
                            (cell.value is None or cell.data_type == kind), f"Periksa {sheet.title} {cell.coordinate}")
    finally:
        wb.close()


def build(data, dest):
    matrices_out = matrices(data)
    book = Workbook()
    book.remove(book.active)
    for title, matrix in zip(TABS, matrices_out):
        sheet = book.create_sheet(title)
        sheet.freeze_panes = "A2"
        widths = [40, 15, 27, 13, 15, 34, 18, 12, 55, 12, 40, 18, 22] if title == TABS[0] else [34, 18, 12]
        for col, width in enumerate(widths, 1):
            sheet.column_dimensions[get_column_letter(col)].width = width
        for row, values in enumerate(matrix, 1):
            lines = 1
            for col, value in enumerate(values, 1):
                cell = sheet.cell(row, col)
                if value not in (None, ""):
                    cell.value = value
                    if isinstance(value, str):
                        cell.data_type = "s"
                        lines = max(lines, len(wrap(value, int(widths[col-1]*0.8))))
                cell.font = Font(name="Calibri", size=10, bold=row == 1)
                cell.alignment = Alignment(vertical="center", wrap_text=True)
                if row == 1:
                    cell.fill = PatternFill("solid", fgColor="E3EDF3")
                elif title == TABS[0] and ((col == 9 and "perlu dicek" in values[8].lower())
                                         or (col in (7, 8) and not value)):
                    cell.fill = PatternFill("solid", fgColor="FFF2CC")
            require(lines <= 24, "Ringkas teks agar muat")
            sheet.row_dimensions[row].height = max(20, 17*lines)
        if len(matrix) > 1:
            sheet.auto_filter.ref = sheet.dimensions
    dest.mkdir(parents=True, exist_ok=False)
    path = dest / f"ListOrder_DOS_{data['date']}.xlsx"
    pending = dest / ".pending.xlsx"
    with pending.open("xb") as stream:
        book.save(stream)
    verify(pending, matrices_out)
    with path.open("xb") as stream:
        stream.write(pending.read_bytes())
    verify(path, matrices_out)
    pending.unlink()
    return path


def unique(pairs):
    require(len(dict(pairs)) == len(pairs), "Kunci JSON ganda")
    return dict(pairs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        require(args.input.stat().st_size <= 5000000, "JSON melebihi 5 MB")
        order = json.loads(args.input.read_text(encoding="utf-8"), object_pairs_hook=unique)
        print(build(order, args.output), len(order["items"]), "item")
    except (OSError, ValueError, KeyError, TypeError, OverflowError, RecursionError) as exc:
        parser.error(str(exc))
