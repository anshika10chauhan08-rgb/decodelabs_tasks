# Project 2 – Exploratory Data Analysis (EDA)

## Project Overview

This project performs Exploratory Data Analysis (EDA) on the cleaned dataset generated during Project 1 – Data Cleaning & Preparation.

The objective is to understand the dataset by calculating descriptive statistics, identifying patterns and trends, detecting outliers, and summarizing important observations.

## Objectives

- Calculate basic statistical measures
- Analyze numerical and categorical variables
- Identify trends and patterns
- Detect outliers using the IQR method
- Analyze relationships between numerical variables
- Summarize key observations from the dataset

## Technologies Used

- Python
- Pandas
- NumPy
- Microsoft Excel
- Visual Studio Code

## Dataset

The cleaned dataset generated from Project 1 was used for this analysis:

`cleaned_dataset.xlsx`

Using the cleaned dataset ensures that the EDA results are based on data after handling missing values, duplicates, and formatting issues.

## Analysis Performed

### 1. Dataset Overview

The dataset was examined to understand:

- Number of rows and columns
- Column names
- Data types
- First few records

### 2. Descriptive Statistics

Basic statistics were calculated for numerical columns, including:

- Count
- Mean
- Median
- Minimum
- Maximum
- Standard deviation

### 3. Categorical Analysis

Categorical columns were analyzed using:

- Number of unique values
- Frequency counts
- Most common categories

### 4. Outlier Detection

The Interquartile Range (IQR) method was used to identify potential outliers.

The following were calculated:

- Q1 (First Quartile)
- Q3 (Third Quartile)
- IQR
- Lower limit
- Upper limit
- Number of outliers

### 5. Correlation Analysis

Correlation analysis was performed on numerical variables to understand relationships between different numerical columns.

### 6. Trend Analysis

The mean and median of numerical variables were compared to identify possible patterns and skewness in the data.

## Project Structure

```text
Project_2_EDA/
│
├── eda_analysis.py
├── eda_results.xlsx
└── README.md
