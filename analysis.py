# import pandas as pd

# # Read CSV
# df = pd.read_csv("data/employees.csv")

# print("===== Employee Names =====")
# print(df["Name"])

# print("\n=========================\n")

# print("===== Employee Salaries =====")
# print(df["Salary"])

# print("\n=========================\n")

# print("===== Name and Salary =====")
# print(df[["Name", "Salary"]])

# print("\n=========================\n")

# print("===== Employees with Salary > 60000 =====")
# print(df[df["Salary"] > 60000])

# print("\n=========================\n")

# print("===== IT Department Employees =====")
# print(df[df["Department"] == "IT"])

# 5 lesson 
# import pandas as pd

# # Read CSV
# df = pd.read_csv("data/employees.csv")

# print("===== Original Dataset =====")
# print(df)

# print("\n============================\n")

# # Sort Salary (Low to High)
# print("===== Salary: Low to High =====")
# print(df.sort_values(by="Salary"))

# print("\n============================\n")

# # Sort Salary (High to Low)
# print("===== Salary: High to Low =====")
# print(df.sort_values(by="Salary", ascending=False))

# print("\n============================\n")

# # Sort by Age
# print("===== Age: Youngest to Oldest =====")
# print(df.sort_values(by="Age"))

# print("\n============================\n")

# # Sort by Experience
# print("===== Experience: Highest to Lowest =====")
# print(df.sort_values(by="Experience", ascending=False))


# Lesson 6: Add New Columns (Bonus, Tax & Net Salary)
# import pandas as pd

# # Read CSV
# df = pd.read_csv("data/employees.csv")

# # Create Bonus Column (10% of Salary)
# df["Bonus"] = df["Salary"] * 0.10

# # Create Tax Column (5% of Salary)
# df["Tax"] = df["Salary"] * 0.05

# # Create Net Salary Column
# df["Net Salary"] = df["Salary"] + df["Bonus"] - df["Tax"]

# # Display the updated DataFrame
# print(df)

# Lesson 7: groupby()

# import pandas as pd

# # Read CSV
# df = pd.read_csv("data/employees.csv")

# print("===== Average Salary by Department =====")
# print(df.groupby("Department")["Salary"].mean())

# print("\n============================\n")

# print("===== Maximum Salary by Department =====")
# print(df.groupby("Department")["Salary"].max())

# print("\n============================\n")

# print("===== Minimum Salary by Department =====")
# print(df.groupby("Department")["Salary"].min())

# print("\n============================\n")

# print("===== Employee Count by Department =====")
# print(df.groupby("Department")["Name"].count())

# Lesson 8: Data Cleaning

# import pandas as pd

# # Read CSV
# df = pd.read_csv("data/employees.csv")

# print("===== ORIGINAL DATA =====")
# print(df)

# print("\n==============================\n")

# # Check missing values
# print("===== MISSING VALUES =====")
# print(df.isnull().sum())

# print("\n==============================\n")

# # Check duplicate rows
# print("===== DUPLICATE ROWS =====")
# print(df.duplicated().sum())

# print("\n==============================\n")

# # Remove duplicates
# df = df.drop_duplicates()

# # Rename columns
# df.rename(columns={"Salary": "Monthly Salary"}, inplace=True)

# print("===== CLEANED DATA =====")
# print(df)

# # Save cleaned data
# df.to_csv("data/cleaned_employees.csv", index=False)

# print("\nCleaned dataset saved successfully!")

# Lesson 9: NumPy with Pandas
# objective :
# So far we've used Pandas to read and analyze data.

# Now we'll use NumPy to make decisions automatically.

# Real Company Scenario

# The HR manager says:

# Give 10% bonus if salary is ₹60,000 or more.
# Otherwise give 5% bonus.

# Instead of checking each employee manually, we'll use NumPy

# import pandas as pd
# import numpy as np

# # Read CSV
# df = pd.read_csv("data/employees.csv")

# # Bonus Calculation
# # np.where(condition, if_true, if_false)
# df["Bonus"] = np.where(
#     df["Salary"] >= 60000,
#     df["Salary"] * 0.10,
#     df["Salary"] * 0.05
# )

# print(df)

# Lesson 10: HR Salary Report (Mini Project)
# Objective

# Generate an HR report with:

# Monthly Salary
# Bonus
# Tax
# Net Salary
# Salary Category
# Experience Level
# Performance Bonus

# This combines Pandas + NumPy.
# import pandas as pd
# import numpy as np

# # Read CSV
# df = pd.read_csv("data/employees.csv")

# # 10% Bonus if Salary >= 60000 otherwise 5%
# df["Bonus"] = np.where(
#     df["Salary"] >= 60000,
#     df["Salary"] * 0.10,
#     df["Salary"] * 0.05
# )

# # 5% Tax
# df["Tax"] = df["Salary"] * 0.05

# # Net Salary
# df["Net Salary"] = df["Salary"] + df["Bonus"] - df["Tax"]

# # Salary Category
# df["Salary Category"] = np.where(
#     df["Salary"] >= 70000,
#     "High",
#     "Normal"
# )

# # Experience Level
# df["Experience Level"] = np.where(
#     df["Experience"] >= 5,
#     "Senior",
#     "Junior"
# )

# # Performance Bonus
# df["Performance Bonus"] = np.where(
#     df["Performance"] == "Excellent",
#     10000,
#     np.where(
#         df["Performance"] == "Good",
#         5000,
#         2000
#     )
# )

# print(df)
# # df["Bonus"] = Creates a new column.
# # df["Tax"] = 5% salary deduction.

# Import the Pandas library
# Used for reading and analyzing CSV data
# import pandas as pd

# # Import Matplotlib
# # Used for creating charts and graphs
# import matplotlib.pyplot as plt


# # --------------------------------------------------
# # STEP 1: Read the CSV File
# # --------------------------------------------------
# # Load employee data into a DataFrame
# df = pd.read_csv("data/employees.csv")


# # --------------------------------------------------
# # STEP 2: Calculate Average Salary Department-wise
# # --------------------------------------------------
# # Group employees by Department
# # Then calculate the average Salary for each department
# avg_salary = df.groupby("Department")["Salary"].mean()


# # --------------------------------------------------
# # STEP 3: Print Average Salary
# # --------------------------------------------------
# # Display the calculated average salaries in the terminal
# print("Average Salary by Department")
# print(avg_salary)


# # --------------------------------------------------
# # STEP 4: Create a New Figure
# # --------------------------------------------------
# # figsize = Width (8 inches), Height (5 inches)
# plt.figure(figsize=(8, 5))


# # --------------------------------------------------
# # STEP 5: Create Bar Chart
# # --------------------------------------------------
# # X-axis -> Department Names
# # Y-axis -> Average Salary
# plt.bar(avg_salary.index, avg_salary.values)


# # --------------------------------------------------
# # STEP 6: Add Chart Title
# # --------------------------------------------------
# plt.title("Average Salary by Department")


# # --------------------------------------------------
# # STEP 7: Label X-Axis
# # --------------------------------------------------
# plt.xlabel("Department")


# # --------------------------------------------------
# # STEP 8: Label Y-Axis
# # --------------------------------------------------
# plt.ylabel("Average Salary")


# # --------------------------------------------------
# # STEP 9: Add Grid Lines
# # --------------------------------------------------
# # axis="y" means show horizontal grid lines only
# plt.grid(axis="y")


# # --------------------------------------------------
# # STEP 10: Display the Chart
# # --------------------------------------------------
# plt.show()

# Lesson 12: Pie Chart (Employee Distribution)

# Real Company Scenario

# The HR manager asks:

# "How many employees are there in each department?"

# A Pie Chart is perfect for showing proportions.
# ==========================================
# Lesson 12 : Pie Chart using Matplotlib
# ==========================================

# Import Pandas
# import pandas as pd

# # Import Matplotlib
# import matplotlib.pyplot as plt

# # ==========================================
# # STEP 1 : Read CSV File
# # ==========================================
# df = pd.read_csv("data/employees.csv")

# # ==========================================
# # STEP 2 : Count Employees Department-wise
# # ==========================================
# department_count = df["Department"].value_counts()

# # Print in Terminal
# print("Employee Count by Department")
# print(department_count)

# # ==========================================
# # STEP 3 : Create Figure
# # ==========================================
# plt.figure(figsize=(7,7))

# # ==========================================
# # STEP 4 : Create Pie Chart
# # ==========================================
# plt.pie(
#     department_count.values,          # Values
#     labels=department_count.index,    # Labels
#     autopct="%1.1f%%",                # Show percentage
#     startangle=90                     # Start from top
# )

# # ==========================================
# # STEP 5 : Add Title
# # ==========================================
# plt.title("Employee Distribution by Department")

# # ==========================================
# # STEP 6 : Display Chart
# # ==========================================
# plt.show()

# lesson 13: Line Chart + Histogram + Scatter Plot

# Objective

# The HR manager asks:

# How does experience affect salary?
#  How are salaries distributed?
#  Is there any relationship between age and salary?

# We'll answer all three.
# ==========================================
# Lesson 13 : Line Chart, Histogram & Scatter Plot
# ==========================================

# # Import Pandas
# import pandas as pd

# # Import Matplotlib
# import matplotlib.pyplot as plt

# # ==========================================
# # STEP 1 : Read CSV File
# # ==========================================
# df = pd.read_csv("data/employees.csv")

# # ==========================================
# # LINE CHART
# # Salary vs Experience
# # ==========================================

# # Sort data by Experience
# line_data = df.sort_values(by="Experience")

# # Create Figure
# plt.figure(figsize=(8,5))

# # Create Line Chart
# plt.plot(
#     line_data["Experience"],
#     line_data["Salary"],
#     marker="o"
# )

# # Chart Title
# plt.title("Salary vs Experience")

# # X Label
# plt.xlabel("Experience (Years)")

# # Y Label
# plt.ylabel("Salary")

# # Grid
# plt.grid(True)

# # Show Graph
# plt.show()

# # ==========================================
# # HISTOGRAM
# # Salary Distribution
# # ==========================================

# plt.figure(figsize=(8,5))

# plt.hist(
#     df["Salary"],
#     bins=5
# )

# plt.title("Salary Distribution")

# plt.xlabel("Salary")

# plt.ylabel("Number of Employees")

# plt.grid(True)

# plt.show()

# # ==========================================
# # SCATTER PLOT
# # Age vs Salary
# # ==========================================

# plt.figure(figsize=(8,5))

# plt.scatter(
#     df["Age"],
#     df["Salary"]
# )

# plt.title("Age vs Salary")

# plt.xlabel("Age")

# plt.ylabel("Salary")

# plt.grid(True)

# plt.show()

# =====================================================
# Lesson 14 : Employee Analytics Dashboard
# =====================================================

# Import Pandas
import pandas as pd

# Import Matplotlib
import matplotlib.pyplot as plt

# =====================================================
# STEP 1 : Read CSV File
# =====================================================
df = pd.read_csv("data/employees.csv")

# =====================================================
# STEP 2 : Create Dashboard Window
# =====================================================
plt.figure(figsize=(15,10))

# =====================================================
# CHART 1 : Bar Chart
# Average Salary by Department
# =====================================================
plt.subplot(2,3,1)

avg_salary = df.groupby("Department")["Salary"].mean()

plt.bar(avg_salary.index, avg_salary.values)

plt.title("Average Salary")
plt.xlabel("Department")
plt.ylabel("Salary")

# =====================================================
# CHART 2 : Pie Chart
# Employee Distribution
# =====================================================
plt.subplot(2,3,2)

department_count = df["Department"].value_counts()

plt.pie(
    department_count.values,
    labels=department_count.index,
    autopct="%1.1f%%"
)

plt.title("Department Distribution")

# =====================================================
# CHART 3 : Line Chart
# Salary vs Experience
# =====================================================
plt.subplot(2,3,3)

line_data = df.sort_values(by="Experience")

plt.plot(
    line_data["Experience"],
    line_data["Salary"],
    marker="o"
)

plt.title("Salary vs Experience")
plt.xlabel("Experience")
plt.ylabel("Salary")

# =====================================================
# CHART 4 : Histogram
# Salary Distribution
# =====================================================
plt.subplot(2,3,4)

plt.hist(df["Salary"], bins=5)

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Employees")

# =====================================================
# CHART 5 : Scatter Plot
# Age vs Salary
# =====================================================
plt.subplot(2,3,5)

plt.scatter(
    df["Age"],
    df["Salary"]
)

plt.title("Age vs Salary")
plt.xlabel("Age")
plt.ylabel("Salary")

# =====================================================
# STEP 3 : Adjust Layout
# =====================================================
plt.tight_layout()

# =====================================================
# STEP 4 : Show Dashboard
# =====================================================
plt.show()