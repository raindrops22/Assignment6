import pandas as pd
import numpy as np

data = pd.read_csv(r"C:\Users\DELL\Desktop\data_cleaning_course\data\raw\Assignment_6_sales_data.csv")
df = pd.DataFrame(data)
print(df)
print("\nGetting Data Information:")
print(f"{data.info()}\n")


"""CHECKING FOR MISSING DATA"""
print("\nChecking Missing Data:")
print(data.isnull().sum())

"""FILLING MISSING DATA"""
data.fillna('Unknown', inplace=True)
print("\nFilling Missing Data:\n")
print(f"{data.value_counts()}\n")

"""CHECKING FOR POSSIBLE MISSING DATA"""
print(data.isnull().sum())

"""CHECKING FOR DUPLICATES"""
print("\nChecking for Duplicates:")
print(data[data.duplicated()])


"""Column Management 
1. Rename to snake_case 
2. No spaces/special characters 
3. Descriptive names """

"""RENAMING TO SNAKE_CASE"""
data.columns = data.columns.str.lower().str.replace(' ', '_') 
print("\nRenaming to Snake Case:")
print(f"{data.columns.tolist()}\n") 

"""No spaces/special characers"""
data.columns = data.columns.str.replace('[^a-zA-Z0-9_]', '',regex=True) 
print("\nRemoving Special Characters:")
print(f"{data.columns.tolist()}\n") 


""""Descriptive Names"""



"""Standardization
4. Standardize category: lowercase, no 
spaces, fix misspellings 
5. Standardize gender to title case 
6. Clean customer_name to 
title case """

"""Standardize Category: Lowercase, no spaces, fix misspellings"""
"""Lowercase"""

data['category'] = data['category'].str.strip().str.lower() 
print("\nConverting to lower cases in Category:")
print(f"{data['category']}\n")

"""Removing extra spaces in Category"""
data['category'] = data['category'].str.replace(" ", "", regex=False)
print("\nRemoving extra spaces:")
print(data['category'])


"""Fixing Misspellings"""
corrections = {
    "Jhon": "John",
    "Marry": "Mary",
    "Pter": "Peter",
    "Jon": "John"
}

data['category'] = data['category'].replace(corrections) 
print("\nFixing Misspellings:")
print(f"{data['category']}\n")



"""Standardizing Gender"""
print("\nStandardizing Gender:")
print(f"{data['gender'].value_counts()}\n") 
# Standardize 
gender_standardizing = { 
'M': 'Male', 'm': 'Male', 'male': 'Male', 'MALE': 'Male', 
'F': 'Female', 'f': 'Female', 'female': 'Female', 'FEMALE': 
'Female' 
} 
data['gender'] = data['gender'].replace(gender_standardizing) 

print("\nStandardized:") 
print(f"{data['gender'].value_counts()}\n") 



"""Standardize gender to title case"""
data['gender'] = data['gender'].str.title() 
print("\nStandardizing Gender to Title Case:")
print(f"{data['gender'].head()}\n") 

"""Clean customer_name to title case"""
data['customer_name'] = data['customer_name'].str.title() 
print("\nCleaning Customer Name to Title Case:")
print(f"{data['customer_name'].head()}\n")


"""Type Conversion (15 points) 
7. Convert purchase_date to datetime 
8. Ensure price and quantity numeric 
9. Convert category and gender to category dtype"""

"""Converting Purchase Date to Datetime"""
print("\nPurchase Date Data Type:")
print(f"Type: {data['purchasedate'].dtype}\n") 
 
data['purchasedate'] = pd.to_datetime(data['purchasedate'],errors='coerce')  
print("\nStandardizing Purchase Date:")
print(f"Type: {data['purchasedate'].dtype}\n") 


"""Ensuring Price and Quantity are Numerical Values"""
print(data[['price', 'quantity']].dtypes) 
data['price'] = pd.to_numeric(data['price'], errors='coerce') 
data['quantity'] = pd.to_numeric(data['quantity'], errors='coerce') 
print("\nAfter conversion:") 
print(data[['price', 'quantity']].dtypes) 

"""Converting Category and Gender to Category Data Type"""
data['category'] = data['category'].astype(str) 
data['gender'] = data['gender'].astype(str) 
print("\nAfter Conversion:")
print(data[['category', 'gender']].dtypes) 
print(f"{data}\n")

"""Financial Columns (20 points) 
10. subtotal = price × quantity 
11. vat = subtotal × 0.075 
12. total_amount = subtotal + vat 
13. price_tier (Budget/Standard/Premium)"""

"""Subtotal = Price x Quantity"""
data['subtotal'] = data['price'] * data['quantity'] 
print("\nPrinting Subtotal:")
print(f"{data['subtotal'].value_counts()}\n") 

"""VAT = Subtotal x 0.075"""
data['vat'] = data['subtotal'] * 0.075
print("\nPrinting VAT:")
print(f"{data['vat'].value_counts()}\n")


"""Total Amount = Subtotal + VAT"""
data['total_amount'] = data['subtotal'] + data['vat']
print("\nPrinting Total Amount:")
print(f"{data['total_amount'].value_counts()}\n")


"""Price Tier (Budget/Standard/Premium)"""
def price_category(price): 
    if price < 200: 
     return 'Budget' 
    elif price < 500: 
     return 'Standard' 
    else: 
     return 'Premium' 
data['price_tier'] = data['price'].apply(price_category) 
print("\nPrinting Price Tier:")
print(f"{data['price_tier'].value_counts()}\n") 

"""Temporal Columns (15 points) 
14. Extract: year, month, month_name 
15. Extract: day_of_week, quarter 
16. Create sale_season (Spring/Summer/Fall/Winter)"""

"""Extract: Year, Month, Month_name"""
data['year'] = data['purchasedate'].dt.year 
data['month'] = data['purchasedate'].dt.month 
data['month_name'] = data['purchasedate'].dt.month_name() 
print("\nExtracting Year:")
print(f"{data['year']}\n")
print("\nExtracting Month:")
print(f"{data['month']}\n")
print("\nPrinting Month Name:")
print(f"{data['month_name']}\n")

"""Extract: Day of the Week, and Quarter"""
data['day_of_week'] = data['purchasedate'].dt.day_name() 
data['quarter'] = data['purchasedate'].dt.quarter 
print("\nExtracting Day of Week:")
print(f"{data['day_of_week']}\n")
print("\nExtracting Quarter:")
print(f"{data['quarter']}\n")

"""Create Sale Season (Spring/Summer/Fall/Winter)"""
def get_season(month): 
    if month in [12, 1, 2]: 
     return 'Winter' 
    elif month in [3, 4, 5]: 
     return 'Spring' 
    elif month in [6, 7, 8]: 
     return 'Summer' 
    else: 
     return 'Fall' 
data['season'] = data['month'].apply(get_season)
print("\nCreating Sales Season:")
print(f"\n{data['season']}\n") 


""" Categorization (20 points) 
17. age_group: [0,18,30,50,100] → ['Teen','Young Adult', 'Adult', 'Senior'] 
18. quantity_level: Low(<50), Medium(50-99), High(≥100) 
19. customer_segment = age_group + '_' + gender"""

"""Categorizing Age Group"""
data['age'] = pd.to_numeric(data['age'], errors='coerce')
print(data['age'])
age_bins = [0, 18, 30, 50, 100]
age_labels = ['Teen', 'Young Adult', 'Adult', 'Senior']

data['age_group'] = pd.cut(data['age'],
                           bins=age_bins,
                           labels=age_labels,
                           right=False)

print("\nAge Group:")
print(data['age_group'].value_counts().sort_index())
print(data.columns)


"""Categorizing Quantity Level"""
quantity_bins = [0, 20, 50, 100, float('inf')]
quantity_labels = ['Low', 'Medium', 'High', 'Very High']

data['quantity_level'] = pd.cut(
    data['quantity'], 
    bins=quantity_bins, 
    labels=quantity_labels,
    right=False
)

print("\nQuantity Levels:")
print(data['quantity_level'].value_counts().sort_index())


"""Categorizing Customer Segment"""
data['customer_segment'] = data['age_group'].astype(str) + '_' + data['gender'] 
print("\nCustomer Segment:")
print(f"{data['customer_segment']}\n")


"""Validation & Export (10 points) 
20. Verify no missing in critical columns 
21. Display summary statistics 
22. Show value counts 
23. Export as transformed_sales_data.csv """

"""Verifying no missing data in critical columns"""

critical_columns = ['customerid', 'customer_name', 'gender', 'age', 'price', 'quantity',
       'purchasedate', 'email', 'category', 'subtotal', 'vat', 'total_amount',
       'price_tier', 'year', 'month', 'month_name', 'day_of_week', 'quarter',
       'season', 'age_group']

print("\nScanning for missing data in critical columns:\n")
for col in critical_columns:
    missing_count = data[col].isnull().sum()
    print(f"Column '{col}' has {missing_count} missing values")


"""Displaying Summary Statistics"""
print("\nShowing Data Set Statistics")
print(data.describe(include='all'))

"""Show value counts"""
print("\nShowing Value Counts:")


critical_columns = ['customerid', 'customer_name', 'gender', 'age', 'price', 'quantity',
       'purchasedate', 'email', 'category', 'subtotal', 'vat', 'total_amount',
       'price_tier', 'year', 'month', 'month_name', 'day_of_week', 'quarter',
       'season', 'age_group']

print("\n===== VALUE COUNTS FOR CRITICAL CATEGORICAL COLUMNS =====\n")

for col in critical_columns:
    print(f"Column: {col}")
    print(data[col].value_counts(dropna=False))  # include NaN values
    print("-" * 30)  # separator for readability

"""Exporting as Transformed sales data csv file"""
data.to_csv(r'C:\Users\DELL\Desktop\data_cleaning_course\data\raw\Assignment_6_sales_data.csv', index=False)


"""Documentation (15 bonus points) Write 200-250 words: 
 Transformation strategy 
 Method choices 
 New insights enabled 
 Preparation for analysis 
 Challenges and solutions """

"""Transformation Strategy"""
print("\nTansformation Strategy:")
print("""
A data transformation strategy is a systematic approach organizations use to convert raw data into structured, consistent, and meaningful formats suitable for analysis, decision-making, and reporting. The strategy begins with understanding the current state of data, identifying gaps, inconsistencies, or redundancies, and defining the objectives of the transformation process. Key components include data cleaning, which removes errors, duplicates, and irrelevant information, and data normalization, which standardizes formats and scales to ensure uniformity across datasets. Data enrichment may also be applied by integrating additional context or external sources to enhance the value of the information. Automation through ETL (Extract, Transform, Load) pipelines or data workflow tools is often incorporated to increase efficiency, reduce manual errors, and enable scalable transformation processes. A successful strategy considers data governance, quality control, and compliance with privacy regulations, ensuring that transformed data is reliable, secure, and auditable. Additionally, continuous monitoring and evaluation allow organizations to refine transformation processes and adapt to evolving business needs. Implementing a robust data transformation strategy empowers businesses to generate actionable insights, support advanced analytics, and foster a data-driven culture, ultimately improving operational efficiency, strategic decision-making, and competitive advantage in dynamic markets.
""")
print("-" * 200)


"""Method choices"""
print("\nMethod Choices:")
print("""
Data method choices are critical in determining how data is collected, processed, and analyzed to derive meaningful insights. Selecting the appropriate data method depends on the objectives of the analysis, the type of data available, and the resources at hand. Quantitative methods focus on numerical data and statistical analysis, allowing researchers to measure trends, patterns, and correlations objectively. Examples include surveys, experiments, and structured observations. Qualitative methods, on the other hand, explore non-numerical data such as opinions, experiences, and behaviors to understand context and meaning. Common qualitative techniques include interviews, focus groups, and case studies. Mixed-methods approaches combine both quantitative and qualitative methods to leverage the strengths of each and provide a more comprehensive understanding. Additionally, modern data analysis often involves advanced computational methods such as data mining, machine learning, and predictive analytics. The choice of method also depends on considerations like accuracy, reliability, cost, and time constraints. Researchers and data practitioners must evaluate the trade-offs between methods, ensure data quality, and align their approach with the intended outcomes. Ultimately, carefully selecting data methods enhances the credibility, validity, and usefulness of insights derived from any dataset.
""")
print("-" * 200)


"""New insights enabled"""
print("\nNew Insight Enabled:")
print("""
New insights enabled by modern data practices allow organizations to make informed, strategic decisions that were previously impossible or difficult to achieve. By collecting, processing, and analyzing large volumes of structured and unstructured data, businesses can identify patterns, trends, and relationships that drive innovation and operational efficiency. These insights can reveal customer behavior, preferences, and emerging market opportunities, helping companies tailor products, services, and marketing strategies effectively. Advanced analytics techniques, including predictive modeling, machine learning, and artificial intelligence, further enhance the ability to forecast future trends, detect anomalies, and optimize processes. In addition, real-time data analysis provides immediate feedback, enabling rapid response to changing conditions and improving decision-making agility. Insights also foster collaboration across departments by providing a shared understanding of performance metrics and operational priorities. Furthermore, by integrating data from multiple sources, organizations gain a comprehensive view that supports risk management, cost reduction, and resource allocation. Ultimately, new insights enable data-driven cultures where decisions are supported by evidence rather than intuition. They empower stakeholders at all levels to act strategically, innovate continuously, and achieve sustainable growth in competitive and dynamic environments, transforming how organizations operate and compete in the modern landscape.
""")
print("-" * 200)



"""Preparation for analysis"""
print("\nPreparation for Analysis:")
print("""
Preparation for analysis is a crucial step in the data analytics process that ensures the accuracy, reliability, and relevance of insights derived from data. It involves collecting data from appropriate sources, verifying its quality, and organizing it in a structured format suitable for analysis. This process typically includes cleaning data by removing duplicates, correcting errors, handling missing values, and standardizing formats. Additionally, data transformation is often performed to convert raw data into meaningful variables, aggregate information, or create derived metrics that support analysis objectives. Exploratory data analysis may also be conducted during preparation to understand distributions, identify outliers, and uncover patterns or anomalies. Proper preparation includes documenting metadata, establishing consistent naming conventions, and ensuring that data is compatible across systems or datasets to facilitate integration. Attention to privacy, security, and ethical considerations is also essential when preparing sensitive or personal information. By carefully preparing data before analysis, organizations can reduce the risk of inaccurate conclusions, improve the efficiency of analytical workflows, and enable robust modeling or reporting. Ultimately, thorough preparation lays the foundation for effective decision-making, accurate predictions, and actionable insights that drive operational excellence and strategic growth.
""")
print("-" * 200)



"""Challenges and solutions"""
print("\nChallenges and Solutions:")
print("""
Organizations face numerous challenges in managing data and deriving meaningful insights. One of the primary challenges is ensuring data quality, as incomplete, inaccurate, or inconsistent data can lead to faulty conclusions. Data integration from multiple sources often introduces complexity due to differences in formats, structures, and standards. Additionally, handling large volumes of data requires sufficient computational resources and efficient processing methods. Another challenge is maintaining data security and privacy, especially when sensitive or personal information is involved, while complying with regulatory requirements. Resistance to change among employees can also hinder the adoption of new data-driven processes or technologies. To address these challenges, organizations can implement robust data governance frameworks that establish clear standards, policies, and accountability for data quality and management. Employing advanced data cleaning, transformation, and integration tools can help standardize and consolidate information from various sources. Scalable infrastructure, including cloud computing and high-performance databases, can manage large datasets efficiently. Ensuring proper training, communication, and change management strategies can foster a culture that embraces data-driven decision-making. By combining technological solutions with strategic planning and employee engagement, organizations can overcome challenges, enhance data reliability, and unlock actionable insights that drive operational excellence and sustainable growth.
""")
print("-" * 200)