# PyAnalytics Expense Tracker (Week 1)

A lightweight command-line expense tracker built with Python's standard library (`csv` and `pathlib`). It loads expense records from a CSV file and provides an interactive terminal menu to inspect all entries, summarize spending by category, and find the highest single expense.

## Features

- **Show all expenses:** Displays every recorded transaction in an aligned table with a grand total.
- **Totals by category:** Groups and sums spending across categories alongside the overall total.
- **Biggest expense:** Finds and prints the date, category, description, and amount of the highest expense.
- **Zero external dependencies:** Uses only built-in Python modules (`csv` and `pathlib`)—no `pip install` required.

## Project Structure

```text
pyanalytics-expence-traker/
├── data/
│   └── expenses.csv
├── main.py
└── README.md
```

## CSV Data Format

`data/expenses.csv` must include the header row `date,category,description,amount`. Example rows from the sample dataset (18 entries covering November–December 2026):

```csv
date,category,description,amount
2026-11-02,Food,Chicken Curry Ingredients,420.00
2026-11-04,Transport,Petrol Refill,650.00
2026-11-05,Utilities,Broadband Bill,799.00
```

## How to Run

### Prerequisites
- Python 3.x installed on your system

### Steps

1. Clone the repository:
   ```bash
   git clone [https://github.com/GaneshMushini/pyanalytics-expence-traker.git](https://github.com/GaneshMushini/pyanalytics-expence-traker.git)
   cd pyanalytics-expence-traker
   ```

2. Run the tracker:
   ```bash
   python main.py
   ```

3. Choose an option (`1`–`4`) from the interactive menu:
   ```text
   === PyAnalytics Expense Tracker (Week 1) ===
   1) Show all
   2) Totals by category
   3) Biggest expense
   4) Quit
   Choose the option (1-4):
   ```

> **Note:** On Linux and macOS, file paths are case-sensitive. Make sure `data_path` in `main.py` points to `Path("data/expenses.csv")` in lowercase to match the `data/` folder name.

## Sample Output

**Option 2 — Totals by category** (using the 18 included rows):
```text
Totals by Category:
Category        Total Amount
-----------------------------
Food            $    2020.00
Transport       $    2500.00
Utilities       $    2038.00
Entertainment   $    1880.00
Groceries       $    2270.50
Health          $     500.00
Education       $     550.00
-----------------------------
Total spent:    $   11758.50
```

**Option 3 — Biggest expense:**
```text
Biggest Expense
Date        : 2026-12-18
Category    : Entertainment
Description : Camping Gear Rental
Amount      : $1400.00
```

## Author

- **GaneshMushini** — [GitHub Profile](https://github.com/GaneshMushini)



## Internship

This project was built during the remote [Python internship](https://www.skill-me-intern.in/internships/python?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe Python internship](https://img.shields.io/static/v1?label=SkillMe&message=Python%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=4005)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=4005



## Internship

This project was built during the remote [Python internship](https://www.skill-me-intern.in/internships/python?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe Python internship](https://img.shields.io/static/v1?label=SkillMe&message=Python%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=4005)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=4005