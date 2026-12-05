# Weekly Study Time Tracker

## Program Plan
- **Data Model (`StudySession`):** Stores `day` (`1`–`7`), `subject`, and `minutes`, and converts entries into CSV rows.
- **Menu Interface (`main()`):** Provides options to add a session (`1`), view saved sessions (`2`), show summary statistics (`3`), display charts (`4`), and exit (`5`).
- **CSV Persistence & Error Handling:** Appends valid entries to `study_log.csv`, validates numeric ranges and non-empty subjects via `try`/`except` and input loops, and handles missing or malformed CSV files gracefully.
- **Data Analysis & Visualization:** Uses `numpy` for total, average, and maximum session minutes, `pandas` for grouping by subject and by day in day order, and `matplotlib` + `seaborn` to generate and save `subject_minutes_bar.png` and `daily_minutes_line.png`.

## Setup and Run Instructions
1. Ensure Python 3 and required packages are installed:
   ```bash
   pip install numpy pandas matplotlib seaborn
2. Open a terminal inside the `weekly-tracker` folder and run:
   ```bash
   python study_tracker.py
```

## Test Results
- **Valid entry:** Added a valid session with option `1` and saw it saved in option `2` and option `3`.
- **Invalid minutes:** Typed bad minutes (like `-12`) and saw a warning message without the program crashing.
- **Missing file:** Renamed `study_log.csv` to `log.csv`, picked option `2`, saw `File 'log.csv' not found.`, then renamed the file back.

## Chart Observations
1. **Subject chart (`subject_minutes_bar.png`):** Math had the highest total study minutes, ahead of Web Dev, Design Thinking, and Python.
2. **Day chart (`daily_minutes_line.png`):** Study minutes fluctuated across days 1–5, dipping to 75 minutes on Thursday and peaking at 120 minutes on Tuesday.
