# exercise 08 - salary calculator

salary = 2500
hours_extra = 12

value_hour = salary / 220 # 11.36
value_extra = value_hour * 1.5 # 17.04 
value_extra_total = value_extra * hours_extra # 204.48 
salary_total = salary + value_extra_total # 2704.48 

print(f'value hour: {value_hour:.2f}') 
print(f'value extra: {value_extra:.2f}') 
print(f'value extra total: {value_extra_total:.2f}') 
print(f'salary total: {salary_total:.2f}') 
