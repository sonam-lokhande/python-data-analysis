
#final project using all  
#05/09/26
#what is the total sales revenue? 
#which products generate the highest revenue?
#which regions performs best?
#what are the monthly sales trends?
#which category has the highest sales??
#what is the average order value?
#which products are more profitable?
#which customer segment generates the most revenue?
#what is the relationship b/w qty,price ,sales?
#are there any unusual/outlier sales?
#which months has the highest and lowest sales?
#what business recommendations can be made from the analysis?

#step1:project Architecture
#Retail sales analysis
#1.import libraries
#2.create/load dataset
#3.understand dataset
#4.data cleaning
#5.feature engineering
#6.numpy analysis
#7.pandas analysis
#8.kpi calculation
#9.exploratory data analysis-EDA
#10.MATPLOTLIB VISUALIZATION
#11.Seaborn visualization
#12.advanced analysis
#13.business insights
#14.final recommendations

#step:2  
#Dataset
#column-------description/meaning  
#order id------Unique Order number 
#CustomerName----name of customer
#Gender-----Customer Gender
#Age--------Customer Age
#Region------sales region
#state------customer state
#Product-----product name
#quantity-----quantity sold
#unitprice-----price per unit
#discount------discount percentege
#paymentMode----payment method

# step3-import required libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

#step4:sample dataset
np.random.seed(42)
n=1000
data={
  "OrderID":np.arange(10001,10001+n),
  "OrderDate":pd.date_range(
  start="2025-01-01",
  periods=n,
  freq="D"
  ),
  "CustomerName":[
    f"Customer_{i}" 
    for i in range(1,n+1) 
  ],
"Gender":np.random.choice(["Male","Female"],n),
"Age":np.random.randint(18,65,n),
"Region":np.random.choice(["north","south","east","west"],n),
"State":np.random.choice(["Maharashtra","Gujrat","Delhi","karnataka","Tamilnadu"],n),
"Category":np.random.choice(["Electronics","Clothing","Furniture","Grocery","Beauty"],n),
"Product":np.random.choice(["Laptop","Mobile","Chair","Shirt","Shoes","Rice","Facecream","Headphones"],n),
"Quantity":np.random.randint(1,10,n),
"UnitPrice":np.random.randint(200,50000,n),
"Discount":np.random.choice([0,5,10,15,20],n),
"PaymentMode":np.random.choice(["cash","UPI","Credit Card","Debit Card"],n),

} 
df=pd.DataFrame(data)

#Adding Costprice column
df["CostPrice"]=df["UnitPrice"]*0.70
print(df[["Product","UnitPrice","CostPrice"]].head())

print(df)

#step-5:understand the Dataset
print(df.head())

#step 6:check number of records
print(df.shape)

#step7:check column names
print (df.columns)

#step 8:for info
df.info()

#step9:stastical analysis
df.describe()

#step10:check missing values
print(df.isnull().sum())

#step11:check duplicate values
print(df.duplicated().sum())
df=df.drop_duplicates()  #remove duplicates

#step12:check unique values
print(df["Category"].unique())
print(df["Category"].nunique())

#step13:Data type conversion
df["OrderDate"]=pd.to_datetime(df["OrderDate"])
print(df["OrderDate"].dtype)

#FEATURE ENGINEERING
#Step 14:Gross Sales
df["Gross sales"]=df["Quantity"]*df["UnitPrice"]
print(df[["Quantity","UnitPrice","GrossSales"]].head())

#step 15:discount amount
df["DiscountAmount"]=df["GrossSales"]*df["Discount"]/100
print(df[["GrossSales","Discount","DiscountAmount"]].head())


#step 16:net sales
df["NetSales"]=df["GrossSales"]-df["DiscountAmount"]
print(df[["GrossSales","DiscountAmount","NetSales"]].head())


#step 17:extract year
df["Year"]=df["OrderDate"].dt.year
print(df[["OrderDate","Year"]].head())

#step 18:extract month
df["Month"]=df["OrderDate"].dt.month
print(df[["OrderDate","Month",]].head())

#step 19: month name
df["MonthName"]=df["OrderDate"].dt.month_name()
print(df[["OrderDate","MonthName"]].head())

#step 20: Quarter
df["Quarter"]=df["OrderDate"].dt.quarter
print(df[["OrderDate","Quarter"]].head())

#step 21: Day Name
df["DayName"]=df["OrderDate"].dt.day_name()
print(df[["OrderDate","DayName"]].head())

#step 22: Age group
df["AgeGroup"]=pd.cut(df["Age"],bins=[0,18,30,45,60,100],labels=["below 18","18-30","31-45","46-60","Above 60"])
print(df[["Age","AgeGroup"]].head())

#step 23: Profit calculation
df["TotalCost"]=df["Quantity"]*df["CostPrice"]
df["Profit"]=df["NetSales"]-df["TotalCost"]
print(df[["NetSales","TotalCost","Profit"]].head())

#step 24: Average sales
average_sales=df["NetSales"].mean()
print("Average Sales:",average_sales)

#step 25: Maximum sales
maximum_sales=df["NetSales"].max()
print("Maximum Sales:",maximum_sales)


#step 26: Minimum sales
minimum_sales=df["NetSales"].min()
print("Minimum Sales:",minimum_sales)

#step 27: Percentile Analysis
Percentiles=df["NetSales"].quantile([0.25,0.50,0.75])
print("Sales Percentiles")
print(Percentiles)

#KPI Using Pandas   
#step 28:Total revenue
total_sales = df["NetSales"].sum()
print(f "Total Sales: ₹{})

#step 29:Total Profit
total_profit = df["Profit"].sum()
print(f "Total Profit: ₹{total_profit:2f}")

#step 30:Total Quantity 
total_quantity = df["Quantity"].sum()
print(f "Total Quantity: {total_quantity}")

#step 31:Average order value
total_revenue = df["NetSales"].sum()
total_orders =df["OrderID"].nunique()
average_order_value=total_revenue/total_orders
print(f "Average Order Value: ₹{average_order_value:2f}")

#category Analysis
#step 32:category wise sales
category_sales =(df.groupby(["Category"])["NetSales"].Sum()
  .sort_values(ascending=False)
)
print (category_sales)


#step 33:category quantity analysis
category_quantity =(df.groupby(["Category"])["Quantity"].Sum()
  .sort_values(ascending=False)
)
print (category_quantity)

#step 34:region analysis
region_sales =(df.groupby(["Region"])["NetSales"].Sum()
  .sort_values(ascending=False)
)
print (region_sales)

#step 35:state analysis
state_sales =(df.groupby(["State"])["NetSales"].Sum()
  .sort_values(ascending=False)
)
print (state_sales)

#step 36:product
# analysis
product_sales =(df.groupby(["Product"])["NetSales"].Sum()
  .sort_values(ascending=False)
)
print (product_sales)

#Top 5 products
top_products =product_sales.head(5)
print(top_products)

#bottom 5 products
bottom_products =(product_sales.sort_values()
.head(5))
print(bottom_products)

#Customer Analysis 37:
customer_sales =(
  df.groupby(["CustomerName"])["NetSales"].Sum()
  .sort_values(ascending=False)
)
print(customer_sales)


#Gender Analysis 38:
gender_sales =(
  df.groupby(["Gender"])["NetSales"].Sum()
  .sort_values(ascending=False)
)
print(gender_sales)


#payment mode analysis 39:
payment_sales =(
  df.groupby(["PaymentMode"])["NetSales"].Sum()
  .sort_values(ascending=False)
)
print(payment_sales)

#monthly sales Analysis 40:
monthly_sales =(
  df.groupby(["Year","Month"])["NetSales"].Sum()
)
print(monthly_sales)

#Monthly sales growth 41:
monthly_sales_df =(df.groupby(df["OrderDate"].dt.to_period("M")["NetSales"].sum().reset.index())
monthly_sales_df["Growth%"]=monthly_sales_df["NetSales"].pct_change()*100)
print(monthly_sales_df)

#line chart-monthly sales 42:
plt.figure(figsize=(12,6))
plt.plot(monthly_sales_df["OrderDate"].astype(str),monthly_sales_df["NetSales"],marker='o')
plt.title ("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Net Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show ()

#bar chart-category sales 43:
plt.figure(figsize=(10,6))
plt.bar(category_sales.index,category_sales.values)
plt.title ("Sales by category")
plt.xlabel("Category")
plt.ylabel("Net Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show ()


#Horizontal bar chart 44:
top_products=(product_sales.head(10).sort_values())
plt.figure(figsize=(10,6))
plt.barh(top_products.index,top_products.values)
plt.title ("Top 10 products by sales")
plt.xlabel("Net Sales")
plt.ylabel("product")
plt.tight_layout()
plt.show ()

#pie chart-region sales 45:
region_sales=(df.groupby("Region")["NetSales"].sum ())
plt.figure(figsize=(10,6))
plt.pie(region_sales.values,labels=region_sales.index,autopct="%1.1f%%")
plt.title ("Sales Distribution by Region")
plt.show ()

#Histogram-Sales Distribution 46:
plt.figure(figsize=(10,6))
plt.hist(df["NetSales"],bins=30)
plt.title (" Distribution of net sales")
plt.xlabel("Net Sales")
plt.ylabel("Frequency")
plt.show ()

#Scatter plot-Quantity vs sales 47:
plt.figure(figsize=(10,6))
sns.scatterplot(data=df,x="Gender",y="NetSales")
plt.title ("Quantity vs net sales")
plt.show ()

#Advance visualization using seaborn
#Seaborn barplot 48:
plt.figure(figsize=(10,6))
sns.barplot(data=df,x="Quantity",y="NetSales",estimator="sum")
plt.title ("Total sales by category")
plt.xticks(rotation=45)
plt.show ()

#countplot:order count by region 49:
plt.figure(figsize=(10,6))
sns.countplot(data=df,x="Region")
plt.title ("Number of Orders by region")
plt.show ()


#boxplot:to identify outliers 50:
plt.figure(figsize=(10,6))
sns.boxplot(data=df,x="Category",y="NetSales")
plt.title ("Sales Distribution by Category")
plt.xticks (rotation=45)
plt.show ()

#sales distribution by gender 51:
plt.figure(figsize=(10,6))
sns.boxplot(data=df,x="Gender",y="NetSales")
plt.title ("Sales Distribution by Gender")
plt.show ()

#age group analysis 52:
age_sales = (df.groupby("AgeGroup")["Netsales"].Sum())
print(age_sales)
plt.figure(figsize=(10,6))
sns.barplot(x=age_sales.index,y=age_sales.values)
plt.title ("Sales by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Net Sales")
plt.show ()

#payment mode 53:
plt.figure(figsize=(10,6))
sns.barplot(data=df,x="PaymentMode",y="NetSales",estimator="sum")
plt.title ("Sales by Payment Mode")
plt.xticks(rotation=30)
plt.show ()

#correlation analysis 54:-only numeric values
numeric_columns=["Age","Quantity","UnitPrice","Discount","Grosssales","DiscountAmount","NetSales","CostPrice","Profit"]
correlation=(df[numeric_columns].corr())
print(correlation)

#correlation heatmap 55:
plt.figure(figsize=(12,8))
sns.heatmap(correlation,annot=True,cmap="coolwarm",fmt=".2f")
plt.title ("Correlation Heatmap")
plt.show ()
#10/09/26 

#step-56:pairplot
sns.pairplot(df[["Age","Quantity","UnitPrice","NetSales","Profit"]])
plt.show()

#step 57:sales by region and category
region_category =(df.groupby(["Region","Category"])["NetSales"].sum().reset_index())
                  
print(region_category)
plt.figure(figsize=((12,6)))
sns.barplot(data=region_category,x="Region",y="NetSales",hue="Category")
plt.title("sales by region and category")
plt.show()

#step58:pivot table analysis
pivot =pd.pivot_table(df,values="NetSales",index="Region",columns="Category",aggfunc="sum")
print(pivot)

#step:59heatmap of region x category
plt.figure(figsize=(12,7))
sns.heatmap(pivot,annot=True,fmt=".0f",cmap="ylgnbu")
plt.title("Region and Category Sales Heatmap")
plt.show()

#step 60:Top 10 customers who generates the highest sales revenue:
customer_sales=df.groupby("CustomerName")
["NetSales"].sum()
top_10_customers=customer_sales.sort_values(ascending=False).head(10)
print(top_10_customers)

#visual
plt.figure(figsize=(12,6))
sns.barplot(x=top_10_customers.values,y=top_10_customers.index)
plt.title("Top 10 Customers by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Customer Name")
plt.show()

#step 61(54):Profit Analysis
profit_analysis=df.groupby("Product")
["Profit"].sum()
.sort_values(ascending=False)
print(profit_analysis)

#visual
sns.barplot(x=profit_analysis.index,y=profit_analysis.values)
plt.title("Profit analysis by product")
plt.xlabel("Product")
plt.ylabel("Total Profit")
plt.xticks(rotation=45)
plt.show()

#step 62:profit margin by category
category_margin =(df.groupby("Category").agg(sales=("NetSales","sum"),profit=("Profit","sum")
                  
 ))
category_margin["profit_margin"]=(
  category_margin["profit"]/category_margin["sales"]
)*100
print(category_margin)

#step 63:Best and Worst category
category_sales =(df.groupby("category")["NetSales"].sum()
                  
 )
best_category =(category_sales.idxmax())
worst_category =(category_sales.idxmin())
print("Best Category",best_category)
print("Worst Category",worst_category)

#step 64:Best Region
category_sales =(df.groupby("Region")["NetSales"].sum()                 
 )

best_region =(region_sales.idxmax())

print("Best Region:",best_region)

#step 65:Best Product
product_sales =(df.groupby("Product")["NetSales"].sum()
 .sort_values(ascending=False)                 
 )

best_product =(product_sales.idxmax()

print("Best Product:",best_product)

#step 66:Highest sales order

highest_order =df.loc[df["NetSales"].idxmax()]

print("Highest Order:",highest_order)

#step 67:Numpy Conditional Analysis
average_sales =(df["NetSales"].mean()
 df["sales_status"]=np.where( df["NetSales"]>=average_sales,"AboveAverage","BelowAverage"              
 )
print(df[["NetSales","sales_status"]].head(10))


#step 68:Analyze sales Level
low_limit=df["NetSales"].quantile(0.25)
high_limit=df["NetSales"].quantile(0.75)              
 
df["Sales_Level"]=np.select(
  [df["NetSales"]<low_limit,df["NetSales"]<high_limit],
  ["Low Sales","Medium Sales"],
  default="High Sales"
)
print (df["Sales_Level"].value_counts())