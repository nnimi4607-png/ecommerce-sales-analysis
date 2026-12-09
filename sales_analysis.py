import pandas as pd
import numpy as np

# read file
df=pd.read_csv("C:/Users/simra/OneDrive/Desktop/Ecommerce_Sales_Analysis/data/Ecom_retail_sales_dataset.csv")
print(df.head())

#KPIs 01
#Total Revenue
Revenue=df['total_amount'].sum()

#KPIs 02
total_profit=df['profit'].sum()

#KPIs 03
total_order=df['order_id'].nunique()

#KPIs 04
average_order_value=Revenue/total_order
print(average_order_value)

#KPIs 05
Average_profit_per_order=total_profit/total_order
print(Average_profit_per_order)

#KPIs 06
total_cus=df['customer_id'].nunique()
print(total_cus)

#KPIs 07
return_order=df['returned']== "Yes"
return_order=return_order.sum()
print(return_order)

rate_of_return=return_order/total_order*100
print(rate_of_return)

#KPIS 08
net_profit_margin=total_profit/Revenue*100
print(net_profit_margin)

#KPIs 09
avg_rating=df['customer_rating'].mean()
print(avg_rating)

#KPIs 10
avg_devivery_time=df['delivery_days'].mean()
print(avg_devivery_time)

#KPIs 11
prod_return=df[df['returned']== "Yes"]
product_return=prod_return.groupby('product_category')['order_id'].count()
print(product_return.sort_values(ascending=False))

#KPIs 12
total_by_category=df.groupby('product_category')['order_id'].count()
return_rate=product_return/total_by_category
print(return_rate)

#feature Extraction
df['Day']=pd.to_datetime(df['order_date']).dt.day

df['Month']=pd.to_datetime(df["order_date"]).dt.month

df['Year']=pd.to_datetime(df['order_date']).dt.year

#KPIs 13
print(df.groupby(['Month'])['total_amount'].sum())

#KPIs 14
print(df.groupby(['Month'])['order_id'].count().sort_values(ascending=False))

#KPIs 15
total_region=df.groupby(['region'])['total_amount'].sum().sort_values(ascending=False)
print(total_region)

#KPIs 16
print(df.groupby(['region'])['order_id'].count().sort_values(ascending=False))    

#KPIs 17
product_category=df.groupby(['product_category'])['total_amount'].sum().sort_values(ascending=False)
print(product_category)

#KPIs 18
Product_Category_wise_Profit=df.groupby(['product_category'])['profit'].sum().sort_values(ascending=False)
print(Product_Category_wise_Profit)

#KPIs 19
region_profit=df.groupby(['region'])['profit'].sum().sort_values(ascending=False)
print(region_profit)

#KPIs 20
Payment_wise_Revenue=df.groupby(['payment_method'])['total_amount'].sum().sort_values(ascending=False)
print(Payment_wise_Revenue)

# df.to_csv("cleaned_ecommerce_sales.csv", index=False)

print(df['quantity'].sum())

