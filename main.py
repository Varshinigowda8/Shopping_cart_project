from product import Product
from user import User

# Create products
iphone = Product(1, "iPhone 15", 75000, 5)
earphones = Product(2, "Earphones", 500, 10)

# Create user
user = User(101, "Varshini", "varshini@example.com")

# Add products
try:
    user.cart.add_product(iphone, 3)
    user.cart.add_product(earphones, 2)
except ValueError as e:
    print(f"Error: {e}")

# Apply coupon
try:
    user.cart.apply_coupon("NEW50")
except ValueError as e:
    print(f"Coupon Error: {e}")

# View cart
user.view_cart()

# Checkout
try:
    print(user.place_order("UPI"))
except ValueError as e:
    print(f"Checkout Error: {e}")

# Check remaining stock
print(f"\n📦 Remaining Stock:")
print(f"{iphone.name}: {iphone.stock_quantity}")
print(f"{earphones.name}: {earphones.stock_quantity}")
