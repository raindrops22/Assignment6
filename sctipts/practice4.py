import pandas as pd
data = pd.read_csv(r"C:\Users\DELL\Desktop\data_cleaning_course\data\raw\class_work_2.csv")




# Dropping Missing Values for customer_id
# Before 
print(f"\nRows before: {len(data)}\n") 
print(f"\nMissing Customer_ID: {data['Customer_ID'].isnull().sum()}\n") 
# Drop rows where customer_id is missing 
data.dropna(subset=['Customer_ID'], inplace=True) 
# After 
print(f"\nRows after: {len(data)}\n") 


# Filling the Missing Values for customer_id

# Before 
print("\nMissing Customer_ID:\n", data['Customer_ID'].isnull().sum()) 
print(f"\n{data['Customer_ID'].value_counts()}\n") 
# Fill with "Unknown" 
data['Customer_ID'].fillna('Unknown', inplace=True) 
# After 
print("\nAfter filling:\n") 
print(f"\n{data['Customer_ID'].value_counts()}\n") 
print(type(data['Customer_ID']))
print(data['First_Name'].info())