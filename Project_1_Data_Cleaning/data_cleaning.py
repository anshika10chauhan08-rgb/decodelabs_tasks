import pandas as pd
import numpy as np

# ============================================================
# PROJECT 1: DATA CLEANING & PREPARATION
# ============================================================

# 1. LOAD DATASET
file_path = "data/Dataset for Data Analytics - Sheet1.xlsx"

df = pd.read_excel(file_path)

print("=" * 60)
print("ORIGINAL DATASET")
print("=" * 60)

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData information:")
df.info()


# ============================================================
# 2. CHECK MISSING VALUES
# ============================================================

print("\n" + "=" * 60)
print("MISSING VALUE ANALYSIS")
print("=" * 60)

missing_values = df.isnull().sum()

print("\nMissing values in each column:")
print(missing_values)

print("\nColumns containing missing values:")
print(missing_values[missing_values > 0])

missing_percentage = (df.isnull().sum() / len(df)) * 100

print("\nMissing value percentage:")
print(missing_percentage[missing_percentage > 0])


# ============================================================
# 3. REMOVE DUPLICATE ROWS
# ============================================================

print("\n" + "=" * 60)
print("DUPLICATE ANALYSIS")
print("=" * 60)

duplicate_rows = df.duplicated().sum()

print("\nDuplicate rows before cleaning:", duplicate_rows)

df = df.drop_duplicates()

print("Duplicate rows after cleaning:", df.duplicated().sum())


# ============================================================
# 4. CHECK DUPLICATE IDs
# ============================================================

print("\n" + "=" * 60)
print("ID VALIDATION")
print("=" * 60)

# Automatically search for a likely ID column
id_columns = [
    col for col in df.columns
    if "id" in str(col).lower()
]

if id_columns:
    id_column = id_columns[0]

    print("ID column detected:", id_column)

    duplicate_ids = df[id_column].duplicated().sum()

    print("Duplicate IDs before ID cleaning:", duplicate_ids)

    # Remove duplicate IDs while keeping first occurrence
    df = df.drop_duplicates(subset=[id_column], keep="first")

    print("Duplicate IDs after cleaning:",
          df[id_column].duplicated().sum())

else:
    print("No ID column detected.")


# ============================================================
# 5. CLEAN TEXT COLUMNS
# ============================================================

print("\n" + "=" * 60)
print("TEXT CLEANING")
print("=" * 60)

text_columns = df.select_dtypes(include=["object", "string"]).columns

for column in text_columns:

    # Remove leading/trailing spaces
    df[column] = df[column].astype("string").str.strip()

print("Leading and trailing spaces removed from text columns.")


# ============================================================
# 6. CLEAN COUPON CODE
# ============================================================

if "CouponCode" in df.columns:

    df["CouponCode"] = (
        df["CouponCode"]
        .astype("string")
        .str.strip()
        .str.upper()
    )

    print("CouponCode cleaned successfully.")


# ============================================================
# 7. DETECT AND CORRECT DATE COLUMNS
# ============================================================

print("\n" + "=" * 60)
print("DATE CLEANING")
print("=" * 60)

date_columns = [
    col for col in df.columns
    if any(word in str(col).lower()
           for word in ["date", "dob", "time"])
]

if date_columns:

    for column in date_columns:

        print("\nProcessing date column:", column)

        # Convert values to proper datetime
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

        invalid_dates = df[column].isna().sum()

        print("Invalid/missing dates:", invalid_dates)

else:

    print("No date column detected.")


# ============================================================
# 8. CONVERT NUMERIC COLUMNS
# ============================================================

print("\n" + "=" * 60)
print("NUMERIC DATA CLEANING")
print("=" * 60)

# Common numeric column names
numeric_keywords = [
    "amount",
    "price",
    "quantity",
    "age",
    "salary",
    "discount",
    "total",
    "score",
    "rating"
]

for column in df.columns:

    column_name = str(column).lower()

    if any(word in column_name for word in numeric_keywords):

        converted = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        df[column] = converted

        print("Processed numeric column:", column)


# ============================================================
# 9. HANDLE MISSING VALUES
# ============================================================

print("\n" + "=" * 60)
print("HANDLING MISSING VALUES")
print("=" * 60)

# Numeric columns → median
numeric_columns = df.select_dtypes(
    include=np.number
).columns

for column in numeric_columns:

    if df[column].isnull().sum() > 0:

        median_value = df[column].median()

        df[column] = df[column].fillna(median_value)

        print(
            f"{column}: Missing values filled with median = {median_value}"
        )


# Text columns → Unknown
text_columns = df.select_dtypes(
    include=["object", "string"]
).columns

for column in text_columns:

    if df[column].isnull().sum() > 0:

        df[column] = df[column].fillna("Unknown")

        print(
            f"{column}: Missing values filled with 'Unknown'"
        )


# Date columns → forward fill
for column in date_columns:

    if column in df.columns:

        df[column] = df[column].ffill()

        print(
            f"{column}: Missing dates handled."
        )


# ============================================================
# 10. STANDARDIZE DATE FORMAT
# ============================================================

for column in date_columns:

    if column in df.columns:

        # Keep dates internally as datetime
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )


# ============================================================
# 11. FINAL VALIDATION
# ============================================================

print("\n" + "=" * 60)
print("FINAL DATA VALIDATION")
print("=" * 60)

print("\nRemaining missing values:")
print(df.isnull().sum())

print("\nRemaining duplicate rows:")
print(df.duplicated().sum())


# Check duplicate IDs again
if id_columns:

    print(
        "\nRemaining duplicate IDs:",
        df[id_column].duplicated().sum()
    )


# Check date columns
if date_columns:

    for column in date_columns:

        invalid_dates = df[column].isna().sum()

        print(
            f"Invalid dates in {column}:",
            invalid_dates
        )


print("\nFinal dataset shape:")
print(df.shape)

print("\nFinal data types:")
print(df.dtypes)


# ============================================================
# 12. SAVE CLEANED DATASET
# ============================================================

output_file = "cleaned_dataset.xlsx"

df.to_excel(
    output_file,
    index=False
)

print("\n" + "=" * 60)
print("CLEANING COMPLETED SUCCESSFULLY")
print("=" * 60)

print("\nCleaned dataset saved as:")
print(output_file)