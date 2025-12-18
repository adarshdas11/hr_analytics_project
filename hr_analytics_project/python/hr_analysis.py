"""
HR Analytics – Employee Attrition Analysis
Author: Adarsh H
Tools: Python (Pandas)
Purpose:
1. Perform exploratory data analysis (EDA)
2. Analyze attrition factors
3. Prepare cleaned dataset for Power BI
"""
import pandas as pd

# Load dataset
df = pd.read_csv("../data/humanresource.csv")

print("Dataset Loaded Successfully")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())


# Attrition Rate
attrition_counts = df['Attrition'].value_counts()
attrition_rate = df['Attrition'].value_counts(normalize=True) * 100

print("\nAttrition Count:")
print(attrition_counts)

print("\nAttrition Rate (%):")
print(attrition_rate)


# Attrition by Department
dept_attrition = (
    df[df['Attrition'] == 'Yes']
    .groupby('Department')
    .size()
    .sort_values(ascending=False)
)

print("\nAttrition by Department:")
print(dept_attrition)

# Attrition by Job Role
role_attrition = (
    df[df['Attrition'] == 'Yes']
    .groupby('JobRole')
    .size()
    .sort_values(ascending=False)
)

print("\nAttrition by Job Role:")
print(role_attrition)


# Convert Attrition to numeric for correlation
df['Attrition_Flag'] = df['Attrition'].map({'Yes': 1, 'No': 0})


# Correlation analysis
corr_features = [
    'Age',
    'MonthlyIncome',
    'YearsAtCompany',
    'TotalWorkingYears',
    'WorkLifeBalance',
    'JobSatisfaction',
    'Attrition_Flag'
]

correlation_matrix = df[corr_features].corr()

print("\nCorrelation with Attrition:")
print(correlation_matrix['Attrition_Flag'].sort_values(ascending=False))



# Export cleaned data for Power BI
df.to_csv("hr_cleaned.csv", index=False)
print("\nCleaned dataset exported for Power BI.")


