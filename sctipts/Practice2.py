import pandas as pd
data = pd.read_csv(r"C:\Users\DELL\Desktop\data_cleaning_course\data\cleaned\dataset_with_missing_values.csv")




# Dropping Missing Values for customer_id
# Before 
print(f"\nRows before: {len(data)}\n") 
print(f"\nMissing Customer_ID: {data['customer_id'].isnull().sum()}\n") 
# Drop rows where customer_id is missing 
data.dropna(subset=['customer_id'], inplace=True) 
# After 
print(f"\nRows after: {len(data)}\n") 


# Filling the Missing Values for customer_id

# Before 
print("\nMissing Customer_ID:\n", data['customer_id'].isnull().sum()) 
print(f"\n{data['customer_id'].value_counts()}\n") 
# Fill with "Unknown" 
data['customer_id'].fillna('Unknown', inplace=True) 
# After 
print("\nAfter filling:\n") 
print(f"\n{data['customer_id'].value_counts()}\n") 



# Dropping Missing Values for First Names

# Before 
print(f"\nRows before: {len(data)}\n") 
print(f"\nMissing First Names: {data['first_name'].isnull().sum()}\n") 
# Drop rows where first_name is missing 
data.dropna(subset=['first_name'], inplace=True) 
# After 
print(f"\nRows after: {len(data)}\n") 



# Filling the Missing Values for First Names

# Before 
print("\nMissing First Names:\n", data['first_name'].isnull().sum()) 
print(f"\n{data['first_name'].value_counts()}\n") 
# Fill with "Unknown" 
data['first_name'].fillna('Unknown', inplace=True) 
# After 
print("\nAfter filling:\n") 
print(f"\n{data['first_name'].value_counts()}\n") 



# Dropping the Missing Values for Last Names 
# Before 
print(f"\nRows before: {len(data)}\n") 
print(f"\nMissing Last Names: {data['last_name'].isnull().sum()}\n") 
# Drop rows where customer_name is missing 
data.dropna(subset=['last_name'], inplace=True) 
# After 
print(f"\nRows after: {len(data)}\n") 


# Filling the Missing Values for Last Names
# Before 
print("\nMissing Last Names:\n", data['last_name'].isnull().sum()) 
print(f"\n{data['last_name'].value_counts()}\n") 
# Fill with "Unknown" 
data['last_name'].fillna('Unknown', inplace=True) 
# After 
print("\nAfter filling:\n") 
print(f"\n{data['last_name'].value_counts()}\n") 



# Dropping Missing Values for Age
print(f"\nRows before: {len(data)}\n") 
print(f"\nMissing Age: {data['age'].isnull().sum()}\n") 
# Drop rows where customer_name is missing 
data.dropna(subset=['age'], inplace=True) 
# After 
print(f"\nRows after: {len(data)}\n") 


# Filling the Missing Values for Age
# Before 
print("\nMissing Age:\n", data['age'].isnull().sum()) 
print(f"\n{data['age'].value_counts()}\n") 
# Fill with "Unknown" 
data['age'].fillna('Unknown', inplace=True) 
# After 
print("\nAfter filling:\n") 
print(f"\n{data['age'].value_counts()}\n") 


# Dropping the Missing Values for Purchase Amount
print(f"\nRows before: {len(data)}\n") 
print(f"\nMissing Purchase Amount: {data['purchase_amount'].isnull().sum()}\n") 
# Drop rows where customer_name is missing 
data.dropna(subset=['purchase_amount'], inplace=True) 
# After 
print(f"\nRows after: {len(data)}\n") 


# Filling the Missing Values for Purchase Amount
# Before 
print("\nMissing Purchase Amount:\n", data['purchase_amount'].isnull().sum()) 
print(f"\n{data['purchase_amount'].value_counts()}\n") 
# Fill with "Unknown" 
data['purchase_amount'].fillna('Unknown', inplace=True) 
# After 
print("\nAfter filling:\n") 
print(f"\n{data['purchase_amount'].value_counts()}\n") 


# Dropping Missing Values for Membership Status
print(f"\nRows before: {len(data)}\n") 
print(f"\nMissing Membership Status: {data['membership_status'].isnull().sum()}\n") 
# Drop rows where customer_name is missing 
data.dropna(subset=['membership_status'], inplace=True) 
# After 
print(f"\nRows after: {len(data)}\n") 


# Filling the Missing Values for Membersip Status
# Before 
print("\nMissing Membership Status:\n", data['membership_status'].isnull().sum()) 
print(f"\n{data['membership_status'].value_counts()}\n") 
# Fill with "Unknown" 
data['membership_status'].fillna('Unknown', inplace=True) 
# After 
print("\nAfter filling:\n") 
print(f"\n{data['membership_status'].value_counts()}\n") 