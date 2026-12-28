# problem statement
# yu are a data analyst working fr a retail company
# yu need t analyze monthly sales data to find insights like

# Total revenue 
# best performing month
# low sales detection
#growth trends

# step 1 : Dataset (Realistic sample)
import numpy as np

#monthly sales data in thousands
months = np.array([
    
    "Jan","Feb","March","April","May","June",
    "July","August","September","October","November","December"
])
sales = np.array([120,150,170,160,180,200,210,190,220,250,270,300])

#step 2
print("Total Sales",np.sum(sales))
print("Average Sales",np.mean(sales))
print("Highest sales",np.max(sales))
print("Lowest sales",np.min(sales))

# step 3:max index
# best and worst month
max_index =np.argmax(sales)
min_index = np.argmin(sales)
print("Best Month:",months[max_index],"_",sales[max_index])
print("Worst Month:",months[min_index],"_",sales[min_index])

#step 4: monthly growth analysis
growth =np.diff(sales)
print("monthly Growth:",growth)

# shows how much sales increased/decreased month to month,

#step 5:High performance month
high_sales = sales[sales>200]
high_months = months [sales>200]

print("High sales months:",high_months)
print("Sales values:",high_sales)

#low performance month
low_sales = sales[sales<150]
low_months = months [sales<150]

print("Low sales months:",low_months)
print("Low Sales values:",low_sales)

# step 6:Reshaping Data(Quarter-wise)
quarter_sales =sales.reshape(4,3)

print("Quarter-wise sales:\n",quarter_sales)
#each row= 1 quarter

# step 7:quarter-wise insights
print("Quarter Totals:",np.sum(quarter_sales,axis=1))
print("Quarter Averages:",np.mean(quarter_sales,axis=1))

# step 8:standard deviation(business risk )
print("sales standard deviation:",np.std(sales))

