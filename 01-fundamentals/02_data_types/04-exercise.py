# Exercise 04 — Purchase Information
# practice: 

client_name = 'Maria Oliveira'
product_name = 'Book'
bought_quantity = 4
unit_price = 27.90
purchase_completed = True

total_purchase_value = bought_quantity * unit_price # is not necessary to declare a variable, but it's good practice to do so

print('---- Purchase Information ----')
print(f'Client: {client_name}, type: {type(client_name)}')
print(f'Product: {product_name}, type: {type(product_name)}')
print(f'Quantity: {bought_quantity}, type: {type(bought_quantity)}')
print(f'Unit Price: R${unit_price:.2f}, type: {type(unit_price)}')
print(f'Purchase Completed: {purchase_completed}, type: {type(purchase_completed)}')
print(f'Total Purchase Value: R${total_purchase_value:.2f}, type: {type(total_purchase_value)}')