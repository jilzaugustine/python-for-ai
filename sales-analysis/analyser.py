import pandas as pd
import os

#read data using pandas
df=pd.read_csv("data/sales.csv")
df["total"]=df["quantity"]*df["price"]
os.makedirs("output",exist_ok=True)
print("csv data:")
print(df)
print(f"{df.shape[0]}rows ,{df.shape[1]}colums")
df.to_excel('output/sales_data.xlsx', index=False)
df.to_csv("output/sales_data.csv",index=False)
df.to_json("output/salkes_data.json",indent=2,orient="records")