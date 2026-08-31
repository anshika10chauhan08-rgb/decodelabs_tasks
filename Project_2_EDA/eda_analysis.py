import pandas as pd
import numpy as np

# ============================================================
# PROJECT 2: EXPLORATORY DATA ANALYSIS (EDA)
# ============================================================

# Load the cleaned dataset from Project 1
file_path = "../Project_1_Data_Cleaning/cleaned_dataset.xlsx"

df = pd.read_excel(file_path)

print("=" * 60)
print("PROJECT 2 - EXPLORATORY DATA ANALYSIS")
print("=" * 60)


# ============================================================
# 1. UNDERSTAND THE DATASET
# ============================================================

print("\n--- DATASET OVERVIEW ---")

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)


# ============================================================
# 2. BASIC STATISTICS
# ============================================================

print("\n" + "=" * 60)
print("BASIC STATISTICS")
print("=" * 60)

numeric_columns = df.select_dtypes(include=np.number).columns

print("\nNumeric columns:")
print(numeric_columns.tolist())

print("\nDescriptive statistics:")
print(df[numeric_columns].describe())


# ============================================================
# 3. COUNT, MEAN, MEDIAN, MINIMUM AND MAXIMUM
# ============================================================

print("\n" + "=" * 60)
print("BASIC STATISTICAL MEASURES")
print("=" * 60)

for column in numeric_columns:

    print("\nColumn:", column)

    print("Count:", df[column].count())
    print("Mean:", df[column].mean())
    print("Median:", df[column].median())
    print("Minimum:", df[column].min())
    print("Maximum:", df[column].max())
    print("Standard Deviation:", df[column].std())


# ============================================================
# 4. CATEGORICAL DATA ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("CATEGORICAL DATA ANALYSIS")
print("=" * 60)

categorical_columns = df.select_dtypes(
    include=["object", "string"]
).columns

for column in categorical_columns:

    print("\nColumn:", column)

    print("Number of unique values:",
          df[column].nunique())

    print("Most frequent values:")

    print(
        df[column]
        .value_counts()
        .head(10)
    )


# ============================================================
# 5. OUTLIER DETECTION USING IQR
# ============================================================

print("\n" + "=" * 60)
print("OUTLIER DETECTION")
print("=" * 60)

outlier_summary = []

for column in numeric_columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    number_of_outliers = len(outliers)

    print("\nColumn:", column)
    print("Q1:", Q1)
    print("Q3:", Q3)
    print("IQR:", IQR)
    print("Lower limit:", lower_limit)
    print("Upper limit:", upper_limit)
    print("Number of outliers:", number_of_outliers)

    outlier_summary.append({
        "Column": column,
        "Q1": Q1,
        "Q3": Q3,
        "IQR": IQR,
        "Lower Limit": lower_limit,
        "Upper Limit": upper_limit,
        "Number of Outliers": number_of_outliers
    })


# ============================================================
# 6. CORRELATION ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("CORRELATION ANALYSIS")
print("=" * 60)

if len(numeric_columns) > 1:

    correlation = df[numeric_columns].corr()

    print("\nCorrelation matrix:")
    print(correlation)

else:

    correlation = pd.DataFrame()

    print("\nNot enough numeric columns for correlation analysis.")


# ============================================================
# 7. TREND ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("TREND ANALYSIS")
print("=" * 60)

for column in numeric_columns:

    mean_value = df[column].mean()
    median_value = df[column].median()

    print("\nColumn:", column)

    if mean_value > median_value:
        print(
            "Observation: Mean is greater than median, "
            "which may indicate higher values or a right-skewed distribution."
        )

    elif mean_value < median_value:
        print(
            "Observation: Mean is lower than median, "
            "which may indicate lower values or a left-skewed distribution."
        )

    else:
        print(
            "Observation: Mean and median are approximately equal."
        )


# ============================================================
# 8. KEY OBSERVATIONS
# ============================================================

print("\n" + "=" * 60)
print("KEY OBSERVATIONS")
print("=" * 60)

print("\n1. The dataset contains",
      df.shape[0], "rows and",
      df.shape[1], "columns.")

print("\n2. Numeric columns analyzed:",
      len(numeric_columns))

print("\n3. Categorical columns analyzed:",
      len(categorical_columns))

total_outliers = sum(
    item["Number of Outliers"]
    for item in outlier_summary
)

print("\n4. Total outliers detected:",
      total_outliers)

if not correlation.empty:

    print(
        "\n5. Correlation analysis was performed "
        "between numerical variables."
    )


# ============================================================
# 9. SAVE ANALYSIS RESULTS
# ============================================================

statistics = df[numeric_columns].describe().T

outlier_df = pd.DataFrame(outlier_summary)

with pd.ExcelWriter(
    "eda_results.xlsx",
    engine="openpyxl"
) as writer:

    statistics.to_excel(
        writer,
        sheet_name="Statistics"
    )

    outlier_df.to_excel(
        writer,
        sheet_name="Outliers",
        index=False
    )

    if not correlation.empty:

        correlation.to_excel(
            writer,
            sheet_name="Correlation"
        )


# ============================================================
# 10. COMPLETION MESSAGE
# ============================================================

print("\n" + "=" * 60)
print("EDA COMPLETED SUCCESSFULLY")
print("=" * 60)

print("\nResults saved to:")
print("eda_results.xlsx")