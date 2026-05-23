import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np

df=pd.read_csv('SuperStoreOrders.csv')

print(df.head())
print(df.columns.to_list())
print(df.shape)
print(df.info())
print(df.describe())
df.dropna(inplace=True)

df.columns=df.columns.str.strip().str.lower().str.replace(' ','_').str.replace(',','')
df['country']=df['country'].str.strip().str.lower().str.replace(',','')
df['product_name']=df['product_name'].str.strip().str.lower().str.replace(',','').str.replace(' ','_')
df['sales']=df['sales'].str.replace(',','').astype(int) 
df.drop_duplicates(inplace=True)


# Question 1: Which product is having the highest Selling?
Highest_sales=df.groupby('product_name')['sales'].sum()
sales_name=Highest_sales.idxmax()
sales_max=Highest_sales.max()
print(f"Highest Sales Product_name is = {sales_name}.")

# Question 2: What is the product that is working on the Selling?
Lowest_sales=df.groupby('product_name')['sales'].sum()
Lowest_name=Lowest_sales.idxmin()
print(f"Lowest Sales Product_name is = {Lowest_name}.")

# Questions 3: Which product is being bought the most by the people of India?
India_sales_product=df[df['country']=='india'].groupby('product_name')['sales'].sum()
India_Highest_sales_product_name=India_sales_product.idxmax()
print(f"India in Highest Sales Product_name is = {India_Highest_sales_product_name}.")
# print(df[df['country']])

#Question 4:Which product is most often delayed in delivery?
df['order_date'] = pd.to_datetime(
    df['order_date'],
    format='mixed',
    dayfirst=True,
    errors='coerce'
)
df['ship_date'] = pd.to_datetime(
    df['ship_date'],
    format='mixed',
    dayfirst=True,
    errors='coerce'
)
df['Delayed']=(df['ship_date']-df['order_date']).dt.days
Delayed_delivery=df.groupby('product_name')['Delayed'].max()
product_delayed=Delayed_delivery.idxmax()
print(f"Most often delayed product_name is  {product_delayed} With Delay of {Delayed_delivery.max()} days.")


# Question 5:Which product is generating the most profit?
Highest_profit=df.groupby('product_name')['profit'].sum()
profit_name=Highest_profit.idxmax()
profit_max=Highest_profit.max()
print(f"Highest profit Product_name is = {profit_name} with {profit_max}.")

# Plotting the yearly profit of the highest profit product
yearly_product=(df[df['product_name']==profit_name].groupby('year')
['profit'].sum())
yearly_product = yearly_product.reindex([2011,2012,2013,2014], fill_value=0)
yearly_product.plot(kind='line', marker="o",linewidth=1)
plt.xlabel("Year")
plt.ylabel("Profit")
plt.title("Yearly Profit of Highest Profit Product")
plt.show()

# Question 6: Which product is generating the least profit?
Lowest_profit=df.groupby('product_name')['profit'].sum()
Lowest_name=Lowest_profit.idxmin()
Lowest_min=Lowest_profit.min()
print(f"Lowest profit Product_name is = {Lowest_name} with {Lowest_min}.")

# Question 7:Which is the product that customers want to buy in the highest quantity?
Quantity=df.groupby('product_name')['quantity'].sum()
Quantity_max=Quantity.idxmax()
Max=Quantity.max()
print(f"Customers is Highest purchase Quantity {Quantity_max} with {Max}.")

# Question 8: Which product is Highest total  shipping cost in India ?
Shipping_cost=df[df['country']=='india'].groupby('product_name')['shipping_cost'].sum()
Shipping_cost_max=Shipping_cost.idxmax()
Shipping_cost_max_value=Shipping_cost.max()
print(f"Highest Shipping Cost Product_name in India is = {Shipping_cost_max} with {Shipping_cost_max_value}.")

# Question 9:What is the profit and discount of the product whose sealing work is being done?

Lowest1=df.groupby('product_name')['sales'].sum()
Lowest2=Lowest1.idxmin()

product_data=df[df['product_name']==Lowest2]
profit=product_data['profit'].sum()
discount=product_data['discount'].sum()
print(f"Profit of the product whose sealing work is being done is = {profit} and Discount is = {discount}.")


#Question 10: How have total sales changed year by year?
yearly= df.groupby('year')['sales'].sum()

yearly.plot(
    kind='line',
    marker='o',  # line mota hoga
)

plt.xlabel("Year")
plt.ylabel("Total Sales")
plt.title("Yearly Sales Trend")
plt.show()
# Question 11: How have total sales changed Month by Month?
df['order_date']=pd.to_datetime(df['order_date'])
df['Month'] = df['order_date'].dt.month
month=df.groupby('Month')['sales'].sum()

ax=month.plot.bar(
)
ax.ticklabel_format(style='plain', axis='y')
plt.xlabel("Monthly Sales ")
plt.ylabel("Total Sales")
plt.title("Monthly Sales Trend")
plt.legend()
plt.show()