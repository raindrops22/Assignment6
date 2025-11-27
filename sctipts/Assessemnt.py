"""IMPORTING DATASET NAMED: PAKISTAN ONLINE PRODUCT SALES; TO PANDAS"""

import pandas as pd
import numpy as np


data = pd.read_csv(r"C:\Users\DELL\Desktop\data_cleaning_course\data\raw\Pakistan_Online_Product_Sales.csv")
student = pd.DataFrame(data)
print(f"\n{student}\n")
print(f"\nData Info:")
print(f"\n{data.info()}\n")

"""PRINTING HEAD"""
print(f"\nPrinting Head:")
print(f"\n{data.head()}\n")

"""PRINTING TAIL"""
print(f"\nPrinting Tail:")
print(f"\n{data.tail()}\n")


"""Checking for Missing Data"""
print(f"\nPrinting Data Length:")
print(f"\n{len(data)}\n")  
print(f"\nMissing Data:") 
print(f"\n{data.isnull().sum()}\n") 


"""CHECKING FOR DUPLICATES"""
print(f"Checking for Duplicates:")
print(f"{data[data.duplicated()]}")
print(data.duplicated().sum())


"""DESCRIBING DATA SET"""
print(f"\nData Description Loading:")
print(f"\n{data.describe()}\n")