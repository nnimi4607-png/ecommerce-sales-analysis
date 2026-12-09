# **DATA CLEANING **

import pandas as pd
import numpy as np

# read file
df=pd.read_csv("C://Users//simra/OneDrive//Desktop//Ecommerce_Sales_Analysis//data//Ecom_retail_sales_dataset.csv")
print(df.head())

#EDA 
print(df.columns)

print(df.info())

print(df.describe())

print(df.duplicated().sum())

#missing col names
missing=df.isnull().sum()
result=missing[missing > 0]
print(result)

#feature Extraction
df['Day']=pd.to_datetime(df['order_date']).dt.day

df['Month']=pd.to_datetime(df["order_date"]).dt.month

df['Year']=pd.to_datetime(df['order_date']).dt.year

#Check data type
print(df['Year'].dtype)

#missing value fill
print(df['customer_age'].mean())

print(df['customer_rating'].mean())

df['customer_age'] = df['customer_age'].fillna(35.7)

df['customer_rating'] = df['customer_rating'].fillna(4.1)

#check again missing  values
print(df.isnull().sum())


