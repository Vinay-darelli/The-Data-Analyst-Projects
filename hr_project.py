import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Data Generation
def generate_hr_data(n=1000):
    np.random.seed(42)
    emp_ids = [f"EMP{i:04d}" for i in range(1, n+1)]
    
    departments = ['Sales', 'Engineering', 'HR', 'Marketing', 'Finance', 'Operations']
    dept_list = np.random.choice(departments, n)
    
    genders = ['Male', 'Female', 'Non-binary']
    gender_list = np.random.choice(genders, n, p=[0.48, 0.48, 0.04])
    
    # Age between 22 and 60
    ages = np.random.randint(22, 61, n)
    
    # Salary based on dept
    base_salaries = {'Sales': 60000, 'Engineering': 90000, 'HR': 55000, 'Marketing': 65000, 'Finance': 75000, 'Operations': 60000}
    salaries = [base_salaries[d] * np.random.uniform(0.8, 1.5) for d in dept_list]
    
    # Performance rating 1 to 5
    ratings = np.random.randint(1, 6, n)
    
    # Tenure in years
    tenure = np.random.randint(1, 15, n)
    
    # Attrition (Yes/No) - influenced by rating and tenure
    attrition_prob = 0.1 + (5 - ratings) * 0.05 - (tenure / 15) * 0.1
    attrition_prob = np.clip(attrition_prob, 0.05, 0.4)
    attrition = np.random.binomial(1, attrition_prob)
    attrition_list = ['Yes' if a == 1 else 'No' for a in attrition]
    
    df = pd.DataFrame({
        'EmployeeID': emp_ids,
        'Department': dept_list,
        'Gender': gender_list,
        'Age': ages,
        'Salary': np.round(salaries, 2),
        'PerformanceRating': ratings,
        'TenureYears': tenure,
        'Attrition': attrition_list
    })
    return df

df = generate_hr_data()
df.to_csv('/home/ubuntu/mastery_projects/hr_dashboard/hr_data.csv', index=False)

# 2. Analysis & Visualization
plt.style.use('fivethirtyeight')

# Department-wise Employee Count
plt.figure(figsize=(10, 6))
sns.countplot(y='Department', data=df, order=df['Department'].value_counts().index, palette='coolwarm')
plt.title('Employee Distribution by Department')
plt.savefig('/home/ubuntu/mastery_projects/hr_dashboard/dept_distribution.png')

# Attrition Analysis
plt.figure(figsize=(8, 6))
attrition_counts = df['Attrition'].value_counts()
plt.pie(attrition_counts, labels=attrition_counts.index, autopct='%1.1f%%', colors=['#66b3ff','#ff9999'])
plt.title('Overall Attrition Rate')
plt.savefig('/home/ubuntu/mastery_projects/hr_dashboard/attrition_rate.png')

# Salary vs Performance
plt.figure(figsize=(10, 6))
sns.boxplot(x='PerformanceRating', y='Salary', data=df)
plt.title('Salary Distribution by Performance Rating')
plt.savefig('/home/ubuntu/mastery_projects/hr_dashboard/salary_performance.png')

print("HR Project Completed. Files generated.")
