
from pathlib import Path
import sqlite3
import pandas as pd


# ============================================================
# 1. FILE PATHS
# ============================================================

# Project 3 is one folder below the repository root.
# Therefore, ../Project_1_Data_Cleaning points to Project 1.
BASE_DIR = Path(__file__).resolve().parent
CLEANED_DATA_PATH = BASE_DIR.parent / "Project_1_Data_Cleaning" / "cleaned_dataset.xlsx"

OUTPUT_PATH = BASE_DIR / "sql_results.xlsx"
DATABASE_PATH = BASE_DIR / "sql_analysis.db"

TABLE_NAME = "analytics_data"


# ============================================================
# 2. LOAD CLEANED DATASET FROM PROJECT 1
# ============================================================

if not CLEANED_DATA_PATH.exists():
    raise FileNotFoundError(
        f"\nCleaned dataset was not found at:\n{CLEANED_DATA_PATH}\n\n"
        "Make sure Project_1_Data_Cleaning contains cleaned_dataset.xlsx."
    )

df = pd.read_excel(CLEANED_DATA_PATH)

print("\n" + "=" * 70)
print("DECODELABS PROJECT 3 - SQL DATA ANALYSIS")
print("=" * 70)

print(f"\nDataset loaded from:\n{CLEANED_DATA_PATH}")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

print("\nColumns in the dataset:")
for column in df.columns:
    print(f" - {column}")


# ============================================================
# 3. CREATE SQLITE DATABASE
# ============================================================

# SQLite is used so the project can be performed completely
# from VS Code without requiring a separate database server.

connection = sqlite3.connect(DATABASE_PATH)

# Replace an existing table so the script can safely be run again.
df.to_sql(TABLE_NAME, connection, if_exists="replace", index=False)

print(f"\nSQLite table created: {TABLE_NAME}")


# ============================================================
# 4. HELPER FUNCTIONS
# ============================================================

def quote_identifier(name):
    """Safely quote an SQLite column/table identifier."""
    return '"' + str(name).replace('"', '""') + '"'


def run_query(query):
    """Run an SQL query and return the result as a DataFrame."""
    return pd.read_sql_query(query, connection)


# Identify useful columns automatically.
numeric_columns = df.select_dtypes(include="number").columns.tolist()
categorical_columns = df.select_dtypes(
    include=["object", "category", "bool"]
).columns.tolist()

# Remove columns that are completely empty from consideration.
numeric_columns = [
    col for col in numeric_columns if df[col].notna().any()
]

categorical_columns = [
    col for col in categorical_columns if df[col].notna().any()
]

numeric_col = numeric_columns[0] if numeric_columns else None
category_col = categorical_columns[0] if categorical_columns else None


# ============================================================
# 5. SQL QUERY 1 - SELECT
# ============================================================

queries = {}

queries["01_Select_All"] = f"""
SELECT *
FROM {quote_identifier(TABLE_NAME)}
LIMIT 10;
"""


# ============================================================
# 6. SQL QUERY 2 - WHERE
# ============================================================

if numeric_col:
    numeric = quote_identifier(numeric_col)

    queries["02_Where_Filter"] = f"""
SELECT *
FROM {quote_identifier(TABLE_NAME)}
WHERE {numeric} IS NOT NULL
  AND {numeric} > (
      SELECT AVG({numeric})
      FROM {quote_identifier(TABLE_NAME)}
  );
"""
else:
    queries["02_Where_Filter"] = f"""
SELECT *
FROM {quote_identifier(TABLE_NAME)}
WHERE 1 = 1
LIMIT 10;
"""


# ============================================================
# 7. SQL QUERY 3 - ORDER BY
# ============================================================

if numeric_col:
    numeric = quote_identifier(numeric_col)

    queries["03_Order_By"] = f"""
SELECT *
FROM {quote_identifier(TABLE_NAME)}
WHERE {numeric} IS NOT NULL
ORDER BY {numeric} DESC
LIMIT 10;
"""
else:
    first_col = quote_identifier(df.columns[0])

    queries["03_Order_By"] = f"""
SELECT *
FROM {quote_identifier(TABLE_NAME)}
ORDER BY {first_col}
LIMIT 10;
"""


# ============================================================
# 8. SQL QUERY 4 - COUNT
# ============================================================

queries["04_Count"] = f"""
SELECT COUNT(*) AS total_records
FROM {quote_identifier(TABLE_NAME)};
"""


# ============================================================
# 9. SQL QUERY 5 - GROUP BY + COUNT
# ============================================================

if category_col:
    category = quote_identifier(category_col)

    queries["05_Group_By_Count"] = f"""
SELECT
    {category} AS category,
    COUNT(*) AS record_count
FROM {quote_identifier(TABLE_NAME)}
GROUP BY {category}
ORDER BY record_count DESC;
"""
else:
    queries["05_Group_By_Count"] = f"""
SELECT COUNT(*) AS total_records
FROM {quote_identifier(TABLE_NAME)};
"""


# ============================================================
# 10. SQL QUERY 6 - SUM
# ============================================================

if numeric_col:
    numeric = quote_identifier(numeric_col)

    queries["06_Sum"] = f"""
SELECT
    SUM({numeric}) AS total_{numeric_col.replace(" ", "_")}
FROM {quote_identifier(TABLE_NAME)}
WHERE {numeric} IS NOT NULL;
"""


# ============================================================
# 11. SQL QUERY 7 - AVG
# ============================================================

if numeric_col:
    numeric = quote_identifier(numeric_col)

    queries["07_Average"] = f"""
SELECT
    AVG({numeric}) AS average_{numeric_col.replace(" ", "_")}
FROM {quote_identifier(TABLE_NAME)}
WHERE {numeric} IS NOT NULL;
"""


# ============================================================
# 12. SQL QUERY 8 - GROUP BY + AVG
# ============================================================

if category_col and numeric_col:
    category = quote_identifier(category_col)
    numeric = quote_identifier(numeric_col)

    queries["08_Group_By_Average"] = f"""
SELECT
    {category} AS category,
    COUNT(*) AS record_count,
    AVG({numeric}) AS average_value
FROM {quote_identifier(TABLE_NAME)}
WHERE {numeric} IS NOT NULL
GROUP BY {category}
ORDER BY average_value DESC;
"""


# ============================================================
# 13. SQL QUERY 9 - HAVING
# ============================================================

if category_col:
    category = quote_identifier(category_col)

    queries["09_Having"] = f"""
SELECT
    {category} AS category,
    COUNT(*) AS record_count
FROM {quote_identifier(TABLE_NAME)}
GROUP BY {category}
HAVING COUNT(*) > 1
ORDER BY record_count DESC;
"""


# ============================================================
# 14. EXECUTE QUERIES
# ============================================================

results = {}

print("\n" + "=" * 70)
print("SQL QUERY RESULTS")
print("=" * 70)

for query_name, query in queries.items():
    try:
        result = run_query(query)
        results[query_name] = result

        print(f"\n--- {query_name} ---")
        print(query.strip())
        print("\nResult:")
        print(result.head(10).to_string(index=False))

    except Exception as error:
        print(f"\n{query_name} could not be executed.")
        print(f"Error: {error}")


# ============================================================
# 15. SAVE RESULTS TO EXCEL
# ============================================================

with pd.ExcelWriter(OUTPUT_PATH, engine="openpyxl") as writer:
    for sheet_name, result in results.items():
        # Excel sheet names have a maximum length of 31 characters.
        safe_sheet_name = sheet_name[:31]
        result.to_excel(writer, sheet_name=safe_sheet_name, index=False)

print("\n" + "=" * 70)
print("PROJECT 3 COMPLETED")
print("=" * 70)

print(f"\nSQL results saved to:\n{OUTPUT_PATH}")
print(f"SQLite database saved to:\n{DATABASE_PATH}")

print("\nSQL concepts demonstrated:")
print("✓ SELECT")
print("✓ WHERE")
print("✓ ORDER BY")
print("✓ GROUP BY")
print("✓ COUNT()")
print("✓ SUM()")
print("✓ AVG()")
print("✓ HAVING")

print("\nThe analysis uses the cleaned dataset from Project 1.")
print("Review the printed results and sql_results.xlsx before submission.")

connection.close()
