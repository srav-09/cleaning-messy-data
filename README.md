# Cleaning sales data
A beginner-friendly project that cleans a messy Excel sales file using Python and pandas.

## What the script fixes
- Cleans names: removes extra spaces, fixes capitalisation and typos 
- Converts bad text like `N/A` and `error` in number columns to blanks
- Removes impossible sales values/outliers (negative or too large)
- Fills missing names using the matching Sales Rep ID
- Drops rows with a missing Year or Postcode
- Removes duplicate rows
- Fills missing sales values with the median

  ## How to run the code
  ```bash
pip install -r requirements.txt
python sales_messy.py
```
Run it from the terminal with the command above. Keep the Excel file in the same folder as the script.
