#!/usr/bin/env python3
# Made by Lucifer
# Telegram: @LuciferXFighter
"""expense-tracker: record expenses and see where your money goes.

Problem: small daily expenses add up, but you have no idea how much
you spend on food, transport, or anything else each month.
"""

import argparse
import csv
import os
import sys
from collections import defaultdict
from datetime import date

DEFAULT_FILE = os.path.expanduser("~/expenses.csv")
FIELDS = ["date", "amount", "category", "note"]


def ensure_file(path):
    if not os.path.exists(path):
        with open(path, "w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()


def add_expense(path, amount, category, note, when):
    ensure_file(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow({"date": when, "amount": f"{amount:.2f}",
                         "category": category, "note": note})
    print(f"Added: {amount:.2f} in {category} on {when}")


def read_expenses(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def summary(path, month=None):
    rows = read_expenses(path)
    if month:
        rows = [r for r in rows if r["date"].startswith(month)]
    if not rows:
        print("No expenses recorded yet.")
        return 0
    by_category = defaultdict(float)
    total = 0.0
    for row in rows:
        try:
            amount = float(row["amount"])
        except ValueError:
            continue
        by_category[row["category"]] += amount
        total += amount
    print(f"Total: {total:.2f}  ({len(rows)} expense(s))")
    print()
    for category, amount in sorted(by_category.items(),
                                   key=lambda item: -item[1]):
        share = 100 * amount / total if total else 0
        print(f"  {category:<15} {amount:>10.2f}  ({share:.0f}%)")
    return 0


def main():
    parser = argparse.ArgumentParser(
        description="Record expenses and see totals by category.")
    parser.add_argument("--file", default=DEFAULT_FILE,
                        help="expenses CSV file (default: ~/expenses.csv)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="record an expense")
    p_add.add_argument("amount", type=float, help="amount spent")
    p_add.add_argument("category", help="e.g. food, transport, rent")
    p_add.add_argument("note", nargs="?", default="",
                       help="optional note")
    p_add.add_argument("--date", default=date.today().isoformat(),
                       help="date YYYY-MM-DD (default: today)")

    p_sum = sub.add_parser("summary", help="show totals by category")
    p_sum.add_argument("--month", help="only this month, e.g. 2026-12")

    sub.add_parser("list", help="list all recorded expenses")

    args = parser.parse_args()
    if args.command == "add":
        add_expense(args.file, args.amount, args.category,
                    args.note, args.date)
    elif args.command == "summary":
        return summary(args.file, args.month)
    elif args.command == "list":
        rows = read_expenses(args.file)
        if not rows:
            print("No expenses recorded yet.")
            return 0
        for row in rows:
            print(f"{row['date']}  {row['amount']:>10}  "
                  f"{row['category']:<12} {row['note']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
