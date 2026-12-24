#!/usr/bin/env python3
"""Generate Muster Roll summary and Wages Register (Excel) from a CSV.

Input CSV columns: name, present_days, half_days, weekly_offs,
monthly_wage, days_in_month.

Payable days = present_days + half_days * 0.5
Wages payable = monthly_wage / days_in_month * payable_days (rounded to Rs).

This is a generic tool. It contains no real worker data; bring your own CSV.
"""

import argparse
import csv
import os
import sys


def load_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def compute(row):
    present = float(row["present_days"])
    half = float(row["half_days"])
    weekly_offs = float(row["weekly_offs"])
    monthly = float(row["monthly_wage"])
    dim = float(row["days_in_month"])
    payable = present + half * 0.5
    wages = round(monthly / dim * payable)
    return {
        "name": row["name"],
        "present": present,
        "half": half,
        "weekly_offs": weekly_offs,
        "payable": payable,
        "monthly_wage": monthly,
        "wages_payable": wages,
    }


def write_workbook(rows, month, out_dir):
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font
    except ImportError:
        print("openpyxl is required: pip install openpyxl", file=sys.stderr)
        raise SystemExit(1)

    os.makedirs(out_dir, exist_ok=True)
    bold = Font(bold=True)

    # Muster summary
    wb = Workbook()
    ws = wb.active
    ws.title = "Muster Summary"
    ws.append([f"Muster Roll Summary — {month}"])
    ws.append(["Name", "Present", "Half Days", "Weekly Offs", "Payable Days"])
    for c in ws[2]:
        c.font = bold
    for r in rows:
        ws.append([r["name"], r["present"], r["half"], r["weekly_offs"], r["payable"]])
    ws.append(["TOTAL", sum(r["present"] for r in rows), sum(r["half"] for r in rows),
               sum(r["weekly_offs"] for r in rows), sum(r["payable"] for r in rows)])
    muster_path = os.path.join(out_dir, f"muster_summary_{month}.xlsx")
    wb.save(muster_path)

    # Wages register
    wb = Workbook()
    ws = wb.active
    ws.title = "Wages Register"
    ws.append([f"Wages Register — {month}"])
    ws.append(["Name", "Payable Days", "Monthly Wage (Rs)", "Wages Payable (Rs)"])
    for c in ws[2]:
        c.font = bold
    for r in rows:
        ws.append([r["name"], r["payable"], r["monthly_wage"], r["wages_payable"]])
    ws.append(["TOTAL", sum(r["payable"] for r in rows), "",
               sum(r["wages_payable"] for r in rows)])
    wages_path = os.path.join(out_dir, f"wages_register_{month}.xlsx")
    wb.save(wages_path)
    return muster_path, wages_path


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", default="sample_data.csv")
    ap.add_argument("--month", default="2026-12", help="YYYY-MM label for output files")
    ap.add_argument("--out-dir", default="out")
    args = ap.parse_args()

    rows = [compute(r) for r in load_rows(args.input)]
    muster, wages = write_workbook(rows, args.month, args.out_dir)
    total = sum(r["wages_payable"] for r in rows)
    print(f"Workers: {len(rows)}  Total wages payable: Rs {total}")
    print(f"Wrote {muster}")
    print(f"Wrote {wages}")


if __name__ == "__main__":
    main()
