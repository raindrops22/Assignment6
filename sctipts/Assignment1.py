# Assignment 1: Creating DataFrame
import pandas as pd

student_record = [
    {'student_id': 'C001', 'Name': 'Obiora James', 'Age': '27', 'Grade': 'B'},
    {'student_id': 'C002', 'Name': 'Abuaja Jesse', 'Age': '26', 'Grade': 'A'},
    {'student_id': 'C003', 'Name': 'Chinedu Charles', 'Age': '28', 'Grade': 'B'},
    {'student_id': 'C004', 'Name': 'Analaba Moses', 'Age': '23', 'Grade': 'A'},
    {'student_id': 'C005', 'Name': 'Chibuzo Emmanuel', 'Age': '25', 'Grade': 'A'}
]
student = pd.DataFrame(student_record)
print(f"\n{student}\n")



# Assignment 2: Setting Custom Index

student = pd.DataFrame(student_record)
student.set_index('student_id', inplace=True)
print(f"\n{student}\n")


# Assignment 3: Loading and Inspecting

sales = pd.read_csv(r"C:\Users\DELL\Desktop\data_cleaning_course\data\raw\sales_data.csv")
study = pd.DataFrame(sales)
# Displaying  First 10 rows
print(f"\n{sales.head(10)}\n")
# Showing DataFrame Shape
print(f"\n{sales.shape}\n")
# Listing Column Names
print(f"\n{sales.columns}\n")
# Checking Data Types
print(f"\n{sales.dtypes}\n")



# Assignment 4: Filtering Data

# All Product with price > 400
product = sales[sales['Price']>20]
print(f"\n{product}\n")

# Stationery Category Records
stationery = sales[(sales['Category'] == 'Stationery')]
print(f"\n{stationery}\n")

# Categories between 50-150

quantity = sales[sales['Quantity'] .between (50,150)]
print(quantity)



# Assignment 5: Complex Filtering
expensive = sales[(sales['Category'] == 'Stationery') & (sales['Price'] < 
300) & (sales['Quantity'] > 50)]
print(expensive)
