import pandas as pd
import matplotlib.pyplot as plt

data_frame = pd.read_csv("dataset/sales_data.csv")

# # # print the data frame
# print(data_frame)

# Get top 5 rows in the data set
print(data_frame.columns)



# Get top 5 rows in the data set
print(data_frame.head(5))

# Get bottom 5 rows in the data set 
print(data_frame.tails(5))

# # Get only the product name, price, and stock
print(data_frame[["product_name", "price", "stock"]])


# # Get info of that data set
print(data_frame.info())

# Dataset Description 
print(data_frame.describe())

product_stocks = data_frame[["product_name", "stock"]]
product_stocks.plot()
plt.show()