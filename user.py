from cart import ShoppingCart

class User:
    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.cart = ShoppingCart()

    def view_cart(self):
        print(f"\n🛒 Cart for {self.name}:")
        for pid, (product, qty) in self.cart.cart_items.items():
            print(f"{product.name} × {qty} = ₹{product.price * qty}")
        print(f"Total (with GST): ₹{self.cart.calculate_total()}")

    def place_order(self, payment_method):
        return self.cart.checkout(payment_method)
