import pandas as pd

ages = pd.Series([25, 30, 35, 40])
# print(ages) 



data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': ['25', '30', '35'],
    'City': ['Lagos', 'Abuja', 'Kano']
}


df = pd.DataFrame(data)
# print(df)


# Check all column types 
# print(df.dtypes) 
# Check specific column 
# print(df['Age'].dtype) 

# print(f"\nPandas version: {pd.__version__}") 


records = [ 
{'Product': 'Pen', 'Price': 200, 'Quantity': 50}, 
{'Product': 'Notebook', 'Price': 500, 'Quantity': 30}, 
{'Product': 'Eraser', 'Price': 100, 'Quantity': 100} 
] 
df = pd.DataFrame(records, index=['Item1', 'Item2', 'Item3']) 
# print(f"\n{df}\n") 


names = ['Alice', 'Bob', 'Charlie'] 
ages = [24, 30, 22] 
cities = ['Lagos', 'Abuja', 'Kano'] 
df = pd.DataFrame({ 
'Name': names, 
'Age': ages, 
'City': cities 
}, index=['Candidate1', 'Candidate2', 'Candidate3']) 

# print(f"\n{df}\n")



Data = pd.read_csv(r"C:\Users\DELL\Desktop\data_cleaning_course\data\raw\customers.csv") 
df = pd.DataFrame(Data)
df.set_index('Customer_id', inplace=True)
# print(f"\n{df}\n")
# df.reset_index(inplace=True)
# df1 = df[['Customer_id', 'Name']]
df.iloc[0:3]
expensive = df[df['Age']>20 | df['Age'] < 40] 
result = df[(df['Age'] == 'df') & (df['Age'] < 
30)] 
# print(f"\n{result}\n")
print(expensive)
print(f"\n{df.iloc[9,4]}\n")
# print(df.loc['C010','Location'])
# print(df.at['C010','Name'])

# print(df)
# print(df.columns)
# print(df[['Gender', 'Age']])



