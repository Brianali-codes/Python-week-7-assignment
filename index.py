# Task 1: Load and Explore the Dataset
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("people.csv")

# Show first 5 rows
print("First 5 rows of dataset:")
print(df.head())

# Show info about dataset
print("\nDataset Info:")
print(df.info())

# Check for missing values
print("\nMissing values:")
print(df.isnull().sum())

# Drop rows with missing values (optional)
df = df.dropna()

# Task 2: Basic Data Analysis
print("\nSummary Statistics:")
print(df.describe(include="all"))

# Add a Year column from Date of birth
df["Year"] = pd.to_datetime(df["Date of birth"], errors="coerce").dt.year

# Example: count people by sex
sex_counts = df["Sex"].value_counts()
print("\nNumber of people by Sex:")
print(sex_counts)

# Example: most common jobs
job_counts = df["Job Title"].value_counts().head(5)
print("\nTop 5 Job Titles:")
print(job_counts)

# Task 3: Data Visualization

# 1. Line chart: Index vs Year of birth
plt.plot(df["Index"], df["Year"])
plt.title("Line Chart: Year of Birth over Index")
plt.xlabel("Index")
plt.ylabel("Year of Birth")
plt.show()

# 2. Bar chart: Top 5 job titles
job_counts.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Top 5 Job Titles")
plt.xlabel("Job Title")
plt.ylabel("Count")
plt.show()

# 3. Histogram: Distribution of Year of birth
df["Year"].plot(kind="hist", bins=20, edgecolor="black")
plt.title("Histogram: Distribution of Birth Years")
plt.xlabel("Year")
plt.show()

# 4. Scatter plot: Index vs Year of birth
plt.scatter(df["Index"], df["Year"], c="blue")
plt.title("Scatter Plot: Index vs Year of Birth")
plt.xlabel("Index")
plt.ylabel("Year of Birth")
plt.show()
