import pandas as pd
from pathlib import Path

# Folder where this script is
BASE_DIR = Path(__file__).parent

INPUT_FILE = BASE_DIR / "Sample-Sales-Data_messy (1).xlsx"
OUTPUT_FILE = BASE_DIR / "cleaned.xlsx"
MAX_VALUE = 100000  # anything above this is treated as a mistake, it is the threshold value

NAME_FIXES = {"Jon": "John", "Ashis": "Ashish"}
NUMBER_COLUMNS = ["Sales_Rep_ID", "Year", "Postcode", "Value"]


def fix_names(df):
    """Remove extra spaces, make 'Title Case', fix known typos."""
    df["Sales_Rep_Name"] = df["Sales_Rep_Name"].str.strip().str.title()
    df["Sales_Rep_Name"] = df["Sales_Rep_Name"].replace(NAME_FIXES)
    return df


def fix_numbers(df):
    """Turn text like 'N/A' or 'error' into blanks (NaN)."""
    for col in NUMBER_COLUMNS:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def remove_bad_values(df):
    """Negative or huge sales values are not real, so blank them out."""
    bad = (df["Value"] < 0) | (df["Value"] > MAX_VALUE)
    df.loc[bad, "Value"] = None
    return df


def fill_missing_names(df):
    """If a name is missing, look it up from another row with the same ID."""
    known = df.dropna(subset=["Sales_Rep_Name"]).drop_duplicates("Sales_Rep_ID")
    id_to_name = dict(zip(known["Sales_Rep_ID"], known["Sales_Rep_Name"]))
    missing = df["Sales_Rep_Name"].isna()
    df.loc[missing, "Sales_Rep_Name"] = df.loc[missing, "Sales_Rep_ID"].map(id_to_name)
    return df


def main():
    if not INPUT_FILE.exists():
        print("File not found:", INPUT_FILE)
        print("Files in this folder:", [f.name for f in BASE_DIR.iterdir()])
        return

  
    df = pd.read_excel(INPUT_FILE, sheet_name="Sheet1")
    print("Before:", df.shape)

    df = fix_names(df)
    df = fix_numbers(df)
    df = remove_bad_values(df)
    df = fill_missing_names(df)

    df = df.dropna(subset=["Postcode", "Year"])  
    df = df.drop_duplicates()                      # removes repeated rows

    median_value = df["Value"].median()            # fills blanks with the middle value
    df["Value"] = df["Value"].fillna(median_value).round(2)

    df.to_excel(OUTPUT_FILE, index=False)

    print("After: ", df.shape)
    print("Blank cells left:", df.isna().sum().sum())
    print("Duplicates left: ", df.duplicated().sum())
    print()
    print(df)

if __name__ == "__main__":
    main()