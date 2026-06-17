import pandas as pd

# Create the employee DataFrame
data = {
    'Name': ['John', 'Mary', 'Bob', 'Sarah', 'Tom', 'Lisa'],
    'Department': ['IT', 'Marketing', 'Sales', 'IT', 'Finance', 'Marketing'],
    'Age': [30, 40, 25, 35, 45, 28],
    'Gender': ['Male', 'Female', 'Male', 'Female', 'Male', 'Female'],
    'Salary': [50000, 60000, 45000, 55000, 70000, 55000],
    'Experience': [3, 7, 2, 5, 10, 4]
}

employee_df = pd.DataFrame(data)

print("Original Employee DataFrame:")
print(employee_df)
print("\n" + "="*60)

# 1. Use iloc to select the first 3 rows
print("1. First 3 rows (using iloc):")
print(employee_df.iloc[:3])
print("\n" + "="*60)

# 2. Use loc to select all rows where Department is "Marketing"
print("2. Employees in Marketing Department (using loc):")
print(employee_df.loc[employee_df['Department'] == 'Marketing'])
print("\n" + "="*60)

# 3. Use iloc to select Age and Gender columns for the first 4 rows
print("3. Age and Gender for first 4 rows (using iloc):")
print(employee_df.iloc[:4][['Age', 'Gender']])
print("\n" + "="*60)

# 4. Use loc to select Salary and Experience for Male employees
print("4. Salary and Experience for Male employees (using loc):")
print(employee_df.loc[employee_df['Gender'] == 'Male', ['Salary', 'Experience']])

#how to run:
python employee_dataframe.py
