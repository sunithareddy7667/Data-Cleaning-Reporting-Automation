import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
data = pd.read_csv("dataset/raw_data.csv", sep=None, engine="python")

# Display first 5 rows
print("\n========== DATASET PREVIEW ==========")
print(data.head())

# Dataset information
print("\n========== DATASET INFORMATION ==========")
print(data.info())

# Dataset shape
print("\n========== DATASET SHAPE ==========")
print("Rows:", data.shape[0])
print("Columns:", data.shape[1])

# Column names
print("\n========== COLUMN NAMES ==========")
print(data.columns.tolist())

# Statistical summary
print("\n========== STATISTICAL SUMMARY ==========")
print(data.describe(include="all"))


# STEP 8: DATA QUALITY CHECK

print("\n========== MISSING VALUES ==========")

missing_values = data.isnull().sum()

print(missing_values[missing_values > 0])

print("\nTotal Missing Values:")
print(data.isnull().sum().sum())


# Check duplicate records
print("\n========== DUPLICATE RECORDS ==========")

duplicates = data.duplicated().sum()

print("Total Duplicate Rows:", duplicates)


# Check duplicate IDs
print("\n========== DUPLICATE CUSTOMER IDs ==========")

print("Duplicate IDs:", data["ID"].duplicated().sum())


# Check data types
print("\n========== DATA TYPES ==========")

print(data.dtypes)


# STEP 9: HANDLE MISSING VALUES AND DUPLICATES

print("\n========== HANDLING MISSING VALUES ==========")

# Fill missing Income values with median
data["Income"] = data["Income"].fillna(data["Income"].median())

print("Missing values after cleaning:")
print(data.isnull().sum().sum())

# Remove duplicate records
print("\n========== REMOVING DUPLICATES ==========")

before = len(data)

data.drop_duplicates(inplace=True)

after = len(data)

print("Records before removing duplicates:", before)
print("Records after removing duplicates:", after)
print("Duplicates removed:", before - after)

# Verify cleaned dataset
print("\n========== CLEANED DATASET ==========")

print(data.head())

print("\nRemaining missing values:", data.isnull().sum().sum())
print("Remaining duplicates:", data.duplicated().sum())


# STEP 10: DATA STANDARDIZATION

print("\n========== DATA STANDARDIZATION ==========")

# Convert date column into datetime format
data["Dt_Customer"] = pd.to_datetime(
    data["Dt_Customer"],
    errors="coerce",
    dayfirst=True
)

# Standardize Education column
data["Education"] = data["Education"].str.strip().str.title()

# Standardize Marital Status column
data["Marital_Status"] = data["Marital_Status"].str.strip().str.title()

# Replace inconsistent marital status values
data["Marital_Status"] = data["Marital_Status"].replace({
    "Together": "In Relationship",
    "Married": "In Relationship",
    "Single": "Single",
    "Divorced": "Divorced",
    "Widow": "Widowed",
    "Alone": "Single",
    "Absurd": "Unknown",
    "Yolo": "Unknown"
})

# Display updated data types
print("\nUpdated Data Types:")
print(data.dtypes)

# Display standardized values
print("\nEducation Categories:")
print(data["Education"].unique())

print("\nMarital Status Categories:")
print(data["Marital_Status"].unique())

print("\nDate Conversion Sample:")
print(data["Dt_Customer"].head())


# STEP 11: SAVE CLEANED DATASET

print("\n========== SAVING CLEANED DATA ==========")

# Create output folder if it doesn't exist
os.makedirs("output", exist_ok=True)

# Save cleaned dataset
data.to_csv("output/cleaned_data.csv", index=False)

print("Cleaned dataset saved successfully!")

print("File location: output/cleaned_data.csv")

# Display final dataset shape
print("Final Rows:", data.shape[0])
print("Final Columns:", data.shape[1])


# STEP 12: DATA ANALYSIS

print("\n========== CUSTOMER DATA ANALYSIS ==========")

# Total customers
total_customers = len(data)
print("Total Customers:", total_customers)

# Average customer income
average_income = data["Income"].mean()
print("Average Customer Income:", round(average_income, 2))

# Average customer age (using 2026 as reference year)
average_age = 2026 - data["Year_Birth"].mean()
print("Average Customer Age:", round(average_age, 2))

# Total spending
data["Total_Spending"] = (
    data["MntWines"] +
    data["MntFruits"] +
    data["MntMeatProducts"] +
    data["MntFishProducts"] +
    data["MntSweetProducts"] +
    data["MntGoldProds"]
)

print("Total Customer Spending:", data["Total_Spending"].sum())

# Average spending
print(
    "Average Customer Spending:",
    round(data["Total_Spending"].mean(), 2)
)

# Education distribution
print("\n========== EDUCATION DISTRIBUTION ==========")
print(data["Education"].value_counts())

# Marital status distribution
print("\n========== MARITAL STATUS DISTRIBUTION ==========")
print(data["Marital_Status"].value_counts())

# Top 5 highest spending customers
print("\n========== TOP 5 CUSTOMERS ==========")

top_customers = data.nlargest(5, "Total_Spending")

print(top_customers[["ID", "Income", "Total_Spending"]])

# Campaign response analysis
print("\n========== CAMPAIGN RESPONSE ==========")

print(data["Response"].value_counts())


# STEP 13: DATA VISUALIZATION

print("\n========== GENERATING GRAPHS ==========")

os.makedirs("output/graphs", exist_ok=True)

# Graph 1: Education Distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=data, x="Education")
plt.title("Customer Education Distribution")
plt.xlabel("Education")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("output/graphs/education_distribution.png")
plt.close()

# Graph 2: Marital Status Distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=data, x="Marital_Status")
plt.title("Customer Marital Status Distribution")
plt.xlabel("Marital Status")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("output/graphs/marital_status.png")
plt.close()

# Graph 3: Income Distribution
plt.figure(figsize=(8, 5))
sns.histplot(data=data, x="Income", bins=30, kde=True)
plt.title("Customer Income Distribution")
plt.xlabel("Income")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("output/graphs/income_distribution.png")
plt.close()

# Graph 4: Campaign Response
plt.figure(figsize=(7, 5))
data["Response"].value_counts().sort_index().plot(
    kind="bar",
    rot=0
)
plt.title("Campaign Response Analysis")
plt.xlabel("Response (0 = No, 1 = Yes)")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig("output/graphs/campaign_response.png")
plt.close()

print("All graphs generated successfully!")
print("Check output/graphs folder.")



# STEP 14: AUTOMATED EXCEL REPORT

print("\n========== CREATING EXCEL REPORT ==========")

import os
from openpyxl import load_workbook

os.makedirs("output", exist_ok=True)

# Summary sheet
summary_df = pd.DataFrame({
    "Metric": [
        "Total Customers",
        "Average Income",
        "Average Age",
        "Total Spending",
        "Average Customer Spending",
        "Total Campaign Responses"
    ],
    "Value": [
        total_customers,
        round(average_income, 2),
        round(average_age, 2),
        int(data["Total_Spending"].sum()),
        round(data["Total_Spending"].mean(), 2),
        int(data["Response"].sum())
    ]
})

# Data quality sheet
quality_df = pd.DataFrame({
    "Data Quality Metric": [
        "Total Records",
        "Total Columns",
        "Missing Values After Cleaning",
        "Duplicate Rows After Cleaning"
    ],
    "Value": [
        len(data),
        len(data.columns),
        int(data.isnull().sum().sum()),
        int(data.duplicated().sum())
    ]
})

# Recreate Excel workbook with three sheets
report_path = "output/automated_report.xlsx"

with pd.ExcelWriter(report_path, engine="openpyxl", mode="w") as writer:
    data.to_excel(writer, sheet_name="Cleaned_Data", index=False)
    summary_df.to_excel(writer, sheet_name="Summary", index=False)
    quality_df.to_excel(writer, sheet_name="Data_Quality", index=False)

# Verify workbook
workbook = load_workbook(report_path)

print("Excel report created successfully!")
print("Available sheets:", workbook.sheetnames)
print("Report size:", os.path.getsize(report_path), "bytes")


# STEP 15: FINAL PROJECT VALIDATION

print("\n========== FINAL PROJECT VALIDATION ==========")

import os
from openpyxl import load_workbook

# Check cleaned dataset
cleaned_file = "output/cleaned_data.csv"

# Check Excel report
excel_file = "output/automated_report.xlsx"

# Check graphs
graph_files = [
    "education_distribution.png",
    "marital_status.png",
    "income_distribution.png",
    "campaign_response.png"
]

print("\n1. CLEANED DATASET")
print("Exists:", os.path.exists(cleaned_file))

if os.path.exists(cleaned_file):
    cleaned_data = pd.read_csv(cleaned_file)
    print("Rows:", len(cleaned_data))
    print("Columns:", len(cleaned_data.columns))

print("\n2. EXCEL REPORT")
print("Exists:", os.path.exists(excel_file))

if os.path.exists(excel_file):
    workbook = load_workbook(excel_file)
    print("Available Sheets:", workbook.sheetnames)

print("\n3. GRAPH VALIDATION")

for graph in graph_files:
    path = "output/graphs/" + graph

    if os.path.exists(path):
        print(graph, "- Generated Successfully")
    else:
        print(graph, "- Missing")

print("\n========== PROJECT VALIDATION COMPLETED ==========")