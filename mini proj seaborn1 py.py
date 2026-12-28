#import pandas seaborn matplotlib
import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt 
import seaborn as sns

#objective
#which product generates the highest sales?

#create sales dataset
data={
"orderid":[1001,1002,1003,1004,1005,1006,1007,1008,1009,1010],
"product":['Laptop','Mobile','Keyboard','Laptop','Mouse','Mobile','Keyboard','Mouse','Laptop','Mobile'],
"category":['Electronics','Electronics','Accessories','Electronics','Accessories','Electronics','Accessories','Accessories','Electronics','Electronics'],
"region":['North','South','East','West','North','East','South','West','North','South'],
"quantity":[2,3,5,1,4,2,6,3,2,4],
"price":[50000,20000,1500,50000,800,20000,1500,8000,50000,20000],
"profit":[10000,6000,500,5000,400,4000,600,300,1200,8000]
}
df=pd.DataFrame(data)
print(df)

#04/09/26
#calculate sales
#sales=Quantity*price
df["sales"]=df["quantity"]*df["price"]
print (df)
    
#understand the dataset
print(df.head())
print(df.tail())
print(df.shape)
    
#which product generates the highest sales?
# 1:first calculate sales by product
product_sales =df.groupby('product')["sales"].sum()
print(product_sales)
    
sns.barplot(data=df,x="product",y="sales",estimator='sum')
plt.title("sales by product")
plt.xlabel("product")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
    
plt.show()

#understanding the estimator
sns.barplot(data=df,x="product",y="sales",estimator="sum")
plt.show()  

    #estimator='mean'
    #estimator='sum'
    #estimator='median'
    
#which region has the highest sales?
sns.barplot(data=df,x='region',y='sales',estimator='sum')
plt.title("Quantity sold by product")
plt.xlabel("Product")
plt.ylabel("Total quantity")
plt.show()
    
#which product sells the most quantity?
sns.barplot(data=df,x='product',y='quantity',estimator='sum')
plt.title("Quantity Sold by Product")
plt.xlabel("Product")
plt.ylabel("Total Quantity")
plt.show()
    
#sales distribution
sns.histplot(data=df,x='sales',bins=10)
plt.title("Sales Distribution")
plt.xlabel("sales")
plt.ylabel("Frequency")
plt.show()
    
#KDE-Sales Distribution curve
sns.histplot(data=df,x='sales',kde=True)  
plt.title("sales distribution with KDE")  
plt.show()
    
#relationship between quantity and sales
sns.scatterplot(data=df ,x='quantity',y='sales')
plt.title("quantity vs sales")
plt.xlabel("quantity")
plt.ylabel("sales ")
plt.show()
    
#what does scatterplot()show?
sns.scatterplot(data =df ,x='quantity',y='sales',hue="product",style="region",size="profit")
plt.title("quantity vs sales by product")
plt.show()
    
    
#sales by region and product
sns.scatterplot(data=df ,x='quantity',y='sales',hue="product")
plt.title("Sales by Region and Product")
plt.xlabel("Quantity")
plt.ylabel("Sales ")
plt.show()
    
#Boxplot detecting outliers
sns.boxplot(data=df ,x='product',y='sales')
plt.title("sales distribution by Product")
plt.xticks(rotation=45)
plt.show()
    
#boxplot by region
sns.boxplot(data=df ,x='region',y='sales')
plt.title("sales distribution by region")
plt.show()
        
#violin plot
sns.violinplot(data=df ,x='product',y='sales')
plt.title("sales distribution by Product")
plt.xticks(rotation=45)
plt.show()
        
#count plot 
sns.countplot(data=df ,x='product')
plt.title("number of orders by product")
plt.xticks(rotation=45)
plt.show()

#05/09/26 
#Heatmap correlation analysis
#correlation tells us how strongly two variables are related
correlation=df[["quantity","price","profit","sales"]].corr()
print(correlation)
sns.heatmap(correlation,annot=True,cmap="coolwarm")
plt.title("correlation heatmap")
plt.show()
    
#pairplot
sns.pairplot(data=df)
plt.show()

#regression plot
sns.regplot(data=df ,x='quantity',y="sales")
plt.title("Regression Plot")
plt.xlabel("Quantity")
plt.ylabel("Sales")
plt.show()

#line plot
sns.lineplot(data=df ,x='quantity',y="sales")
plt.title("Quantity vs Sales")
plt.xlabel("Quantity")
plt.ylabel("Sales")
plt.show()


#facetgrid/relplot
sns.replot(data=df ,x='Quantity',y="sales",hue="product",col="region")
plt.show()


#catplot
sns.catplot(data=df ,x='product',y="sales",kind="bar",estimator=sum)
plt.title("sales by product")
plt.xticks(rotation=45)
plt.show()


#create a sales summary
sales_summary=df['sales'].agg(["mean","sum","max","min"])
print(sales_summary)

#find best product
product_sales=df.groupby("product")
["sales"].sum()

best_product=product_sales.idxmax()

print("Best Product:",best_product)
print("Total Sales:",product_sales.max())



#find best region
region_sales=df.groupby("region")
["sales"].sum()

best_region=region_sales.idxmax()

print("Best Region:",best_region)
print("Total Sales:",region_sales.max())


#find most profitable product
product_profit=df.groupby("product")
["profit"].sum()

most_profitable_product=product_profit.idxmax()

print("Most Profitable Product:",most_profitable_product)
print("Total Profit:",product_profit.max())