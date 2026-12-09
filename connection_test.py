import pandas as pd
from sqlalchemy import URL, create_engine
connection_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="root@123",
    host="localhost",
    port=3306,
    database="ecommerce_analysis"
)

engine = create_engine(connection_url)

print("MySQL connection created!")

df = pd.read_csv("cleaned_ecommerce_sales.csv")
df.head(5).to_sql("ecommerce_sales_test",con=engine, if_exists="replace", index=False)
print(df.shape)
df.to_sql(
    name='clean_ecommerce',
    con=engine,
    if_exists='replace',
    index=False
)