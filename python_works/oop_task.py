# Question: Create a Shopping eKart System

# Write a Python program to create a class named ShoppingCart that simulates a simple online shopping cart system.


# ---

# Attributes:

# customer_name: Name of the customer.

# cart: A dictionary to store items where the key is the item name and the value is a dictionary with:

# price: Price of the item

# quantity: Quantity added to the cart




# ---

# Methods:

# 1. add_item(item_name, price, quantity)

# Add an item to the cart with given price and quantity.

# If the item already exists, update its quantity by adding the new quantity.



# 2. remove_item(item_name)

# Remove an item completely from the cart if it exists.

# If the item does not exist, display an appropriate message.



# 3. update_item(item_name, quantity)

# Update the quantity of a particular item.

# If quantity is set to 0, remove the item from the cart.

# If the item does not exist, show an error message.



# 4. calculate_total()

# Calculate and return the total amount to be paid for all the items in the cart.



# 5. display_cart()

# Display all the items in the cart along with their quantity, price per unit, and total price for that item.



# 6. empty_cart()

# Remove all items from the cart (cart becomes empty).





# ---

# Sample Usage:

# cart = ShoppingCart("Alice")

# cart.add_item("Laptop", 60000, 1)
# cart.add_item("Mouse", 500, 2)
# cart.add_item("Keyboard", 1500, 1)

# cart.display_cart()
# # Should show: Laptop, Mouse, Keyboard with their quantities and prices

# cart.update_item("Mouse", 1)  
# # Now Mouse quantity becomes 1

# cart.remove_item("Keyboard")

# cart.calculate_total()
# # Should return total amount = (60000 * 1) + (500 * 1)

# cart.empty_cart()
# cart.display_cart()
# # Should show the cart is empty


# ---

# Additional Points:

# Use a dictionary inside the cart for flexible management.



# Think about error handling when an item is not found.



class ShoppingKart(name,cart,price,quantity) :

    self.name = name 
    self.cart = ConnectionAbortedError

