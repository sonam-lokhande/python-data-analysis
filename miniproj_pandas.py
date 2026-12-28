#analyze a sales dataset to find:
#Total Sales
#Top selling products
#region wise performance
#monthly trends

#step1:import libraries
import pandas as pd 

#step2:create sample dataset

data = {
    'OrderID':[101,102,103,104,105],
    'Product':["Laptop","Mouse","Keyboard","Laptop","Mouse"],
    'Region':["North","South","East","West","North"],
    'OrderDate':["2024-01-10","2024-01-12","2024-02-05","2024-02-10","2024-03-01"],
    'Quantity':[2,5,3,1,4],
    'Price':[50000,500,1500,50000,500]
}

df=pd.DataFrame(data)

#step3:view data
print(df)
print('-----------------------------------')

#step 4:convert date column
df["OrderDate"] =pd.to_datetime(df['OrderDate'])

# checking data type of step 4
print(df.dtypes)

#step5:create total sales column
df['Total Sales']=df['Quantity']*df['Price']

# step 6:To see new column called Total Sales
print(df.head())

#step7:sales by product
product_sales=df.groupby('Product')['Total Sales'].sum()

#To display
print(product_sales)

#step 8:sales by region
region_sales =df.groupby('Region')['Total Sales'].sum()
print(region_sales)
print(type(region_sales))

#step9: monthly sales analysis
df["Month"]=df['OrderDate'].dt.month

#to see the output
print(df[['OrderDate','Month']].head())

#step 10:Monthly Sales calculation
monthly_sales =df.groupby("Month")["Total Sales"].sum()
print("Monthly Sales:")
print(monthly_sales)

#step 11:top selling product
top_product=product_sales.idxmax()
print(top_product)
print(product_sales.max())
