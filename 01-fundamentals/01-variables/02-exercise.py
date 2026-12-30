# exercise 02 - Product Information
# practice: variable declaration and data storage.

product_name = 'Notebook'
brand = 'Lenovo'
price = 2500.00
stock_quantity = 10
product_available = True

total_value = price * stock_quantity

if product_available:
    availability_status = 'Available'    
else:
    availability_status = 'Not Available'

print('--- Product Information ---')
print(f'Product: {product_name}')
print(f'Brand: {brand}')
print(f'Price: R${price:.2f}')
print(f'Stock Quantity: {stock_quantity}')
print(f'Availability: {availability_status}')
print(f'Total Value in Stock: R${total_value:.2f}')