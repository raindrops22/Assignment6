import pandas as pd 
import numpy as np 
data = { 
'product': ['Pen', 'Notebook', 'Eraser'], 
'price': [200, np.nan, 100], 
'quantity': [50, 30, np.nan] 
} 
df = pd.DataFrame(data) 
df['revenue'] = df['price'] * df['quantity'] 
# print(f"\n{df}\n") 


import pandas as pd 
# df = pd.read_csv(r"C:\Users\DELL\Desktop\data_cleaning_course\data\raw\sales_data.csv") 
# Count missing per column 
missing_count = df.isnull().sum() 
print(missing_count)



missing_percent = (df.isnull().sum() / len(df)) * 100 
print(missing_percent.round(2)) 
print(len(df))

rows_with_missing = df.isnull().any(axis=1).sum() 
print(f"Rows with missing: {rows_with_missing}") 


completely_missing = df.isnull().all() 
print(completely_missing[completely_missing == True]) 


# Rows where customer_name is missing 
df1= pd.read_csv(r"C:\Users\DELL\Desktop\data_cleaning_course\data\raw\customers.csv")
missing_names = df1[df1['Gender'].isnull()] 
print(f"Missing names: {len(missing_names)}") 


# Empty strings are "present" but actually missing 
empty_strings = (df1 == '').sum() 
print("Empty strings per column:") 
print(empty_strings) 




import numpy as np 
# Replace empty strings with NaN 
df.replace('', np.nan, inplace=True) 
print("Before:", (df1 == '').sum().sum()) 
print("After:", df1.isnull().sum().sum()) 



# Before 
print("Missing gender:", df1['Gender'].isnull().sum()) 
print(df1['Gender'].value_counts()) 


# Fill with "Unknown" 
df1['Gender'].fillna('Unknown', inplace=True) 


# After 
print("\nAfter filling:") 
print(df1['Gender'].value_counts()) 



# Before 
print(f"Missing age: {df1['Age'].isnull().sum()}") 
print(f"Mean: {df1['Age'].mean():.2f}, Median: {df1['Age'].median():.2f}") 
# Fill with median 
median_age = df1['Age'].median() 
df1['Age'].fillna(median_age, inplace=True) 
# After 
print(f"\nMissing after: {df1['Age'].isnull().sum()}") 


# Before 
print(f"Missing email: {df['email'].isnull().sum()}") 
# Fill with placeholder 
df['email'].fillna('noemail@unknown.com', inplace=True) 
# After 
print(f"Missing after: {df['email'].isnull().sum()}") 