# My Snack Shop

snack_name = "Chocolate Bar"     
snack_quantity = 3                
snack_price = 2.50                 
is_available = True                 

print("Snack Name:", snack_name)
print("Snack Quantity:", snack_quantity)
print("Snack Price: $", snack_price)
print("Is the snack available?", is_available, "\n")

print(type(snack_name))
print(type(snack_quantity))
print(type(snack_price))
print(type(is_available), "\n")

shop_name = "Snack Shack"
print("Shop Name:", shop_name)  
print("Letters in shop name:", len(shop_name))
print("First letter of shop name:", shop_name[0])

price_a = 1.50
price_b = 3.00

print("Before swapping: Price A =", price_a, ", Price B =", price_b, "\n")

temp = price_a
price_a = price_b
price_b = temp

print("After swapping: Price A =", price_a, ", Price B =", price_b, "\n")
