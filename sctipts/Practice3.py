import pandas as pd
import numpy as np

data = pd.read_csv(r"C:\Users\DELL\Desktop\data_cleaning_course\data\raw\class_work_2.csv")
print(data)

# Dropping Missing Values for customer_id
"""Inpsecting the Database"""
print("\n      INSPECTING DATABASE       \n")
print(f"\nLength of Database: {len(data)}\n")

"""Identifying Missing Values in the Database...""" 
print("      IDENTIFYING MISSING VALUES IN DATABASE      ")
print(f"\nMissing Values in Database: {data.isnull().sum()}\n") 
print(data.info())



"""Idendifying Rows with Missing Values"""
#Rows with at least one missing value 
rows_with_missing_values = data.isnull().any(axis=1).sum() 
print("     ROWS WITH MISSING VALUES    \n")
print(f"Rows with missing values: {rows_with_missing_values}")


"""Dropping Rows with Missing Values in Database """
data.dropna(subset=['Customer_ID', 'First_Name', 'Last_Name', 'Email', 'Age', 'Country', 'Purchase_Amount', 'Purchase_Date'], inplace=True) 
# # After 
# print("    RESOLVING ROWS WITH MISSING VALUES...    ")
# print("    CLEANED DATABSE    ")
# print(data.isnull().sum())
# print(f"\nRows after: {len(data)}\n") 


"""Filling up Missing Values in Database"""
print("   FILLING UP DROPPED VALUES IN DATABSE...")
# Fill with "Unknown" 
data.fillna('Unknown', inplace=True) 
# After 
print("\nAfter Filling:") 
print(data.value_counts()) 
print(data.info())
print(f"\n{data.isnull().sum()}\n")
print(f"\nNew Database: \n")
print(f"\n{data}\n")
print(f"\nData Type for Customer_ID: {type(data['Customer_ID'].info())}\n")
# print(f"\nData Type for First Name: {data['First_Name'].info()}\n")
# print(f"\nData Type for Last name: {data['Last_Name'].info()}\n")
# print(f"\nData Type for Email: {data['Email'].info()}\n")
# print(f"\nData Type for Age: {data['Age'].info()}\n")
# print(f"\nData Type for Country: {data['Country'].info()}\n")
# print(f"\nData Type for Purchase Amount: {data['Purchase_Amount'].info()}\n")
# print(f"\nData Type for Purchase Date: {data['Purchase_Date'].info()}\n")

