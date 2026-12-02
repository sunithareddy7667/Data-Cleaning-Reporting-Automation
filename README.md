# Data Cleaning & Reporting Automation

## Project Overview

Data Cleaning & Reporting Automation is a Python-based project that automates the process of cleaning customer data, performing data analysis, generating visualizations, and creating Excel reports.

The project uses the Customer Personality Analysis dataset to identify missing values, remove duplicates, standardize data, analyze customer information, and generate automated reports.

## Objectives

- Identify and handle missing values.
- Detect and remove duplicate records.
- Standardize inconsistent data formats.
- Perform customer data analysis.
- Generate meaningful data visualizations.
- Automatically generate Excel reports.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- OpenPyXL
- VS Code

## Dataset Information

Dataset: Customer Personality Analysis

- Total Records: 2,240
- Total Columns: 29
- Missing Values Initially: 24
- Duplicate Records: 0

## Project Features

### 1. Data Loading and Exploration
Loads the raw customer dataset and examines its structure, columns, and statistical information.

### 2. Data Cleaning
- Handles missing income values using median imputation.
- Checks and removes duplicate records.
- Standardizes date formats.
- Normalizes education and marital status categories.

### 3. Data Analysis
Analyzes:
- Total customers
- Average customer income
- Average customer age
- Total customer spending
- Education distribution
- Marital status distribution
- Campaign response

### 4. Data Visualization

Generates four graphs:
- Education Distribution
- Marital Status Distribution
- Income Distribution
- Campaign Response Analysis

### 5. Automated Excel Reporting

Generates an Excel report containing three worksheets:

- Cleaned_Data
- Summary
- Data_Quality

## Project Structure

```text
Data_Cleaning_Reporting_Automation/
│
├── dataset/
│   └── raw_data.csv
│
├── output/
│   ├── graphs/
│   │   ├── education_distribution.png
│   │   ├── marital_status.png
│   │   ├── income_distribution.png
│   │   └── campaign_response.png
│   │
│   ├── cleaned_data.csv
│   └── automated_report.xlsx
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Execution

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### Step 2: Navigate to the Project Folder

```bash
cd Data_Cleaning_Reporting_Automation
```

### Step 3: Install Required Packages

```bash
pip install -r requirements.txt
```

### Step 4: Run the Project

```bash
python main.py
```

## Expected Outputs

After successful execution, the project generates:

- Cleaned customer dataset.
- Four data visualization graphs.
- Automated Excel report.
- Data quality validation results.

## Project Results

- Successfully processed 2,240 customer records.
- Handled 24 missing income values.
- Confirmed zero duplicate records.
- Generated four visualization graphs.
- Created an Excel report with three worksheets.
- Successfully validated all generated output files.

## Conclusion

This project demonstrates how Python can automate data cleaning, analysis, visualization, and reporting tasks. It reduces manual effort, improves data quality, and produces structured reports that support better decision-making.

## Author

Developed as part of an internship project in Data Analytics.