# expense-tracker

## The problem
Small daily expenses add up, but you have no idea how much you spend on food, transport, or anything else each month.

## What it does
Records expenses in a CSV file and shows totals by category, with each category's share of the total. You can also filter the summary to a single month.

## Requirements
- Python 3.8+
- Standard library only

## Usage
```bash
python3 expense-tracker.py add <amount> <category> [note] [--date YYYY-MM-DD]
python3 expense-tracker.py summary [--month YYYY-MM]
python3 expense-tracker.py list
```

Expenses are stored in `~/expenses.csv` by default (use `--file` to change it).

## Examples
```bash
python3 expense-tracker.py add 120 food "lunch"
python3 expense-tracker.py add 45 transport
python3 expense-tracker.py summary --month 2026-12
```

## Example output
```
Total: 165.00  (2 expense(s))

  food            120.00  (73%)
  transport        45.00  (27%)
```

## License
MIT
