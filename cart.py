class ShoppingCart:
    def __init__(self):
        self.cart_items = {}  # product_id → (Product, quantity)
        self.coupon_code = None

    def add_product(self, product, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        if quantity > 10:
            raise ValueError("Cannot add more than 10 units")
        if quantity > product.stock_quantity:
            raise ValueError("Not enough stock")
        self.cart_items[product.product_id] = (product, quantity)

    def remove_product(self, product_id):
        if product_id not in self.cart_items:
            raise ValueError("Item not in cart")
        del self.cart_items[product_id]

    def apply_coupon(self, code):
        if code == "NEW50":
            self.coupon_code = code
        else:
            raise ValueError("Invalid coupon")

    def calculate_total(self):
        subtotal = sum(p.price * q for p, q in self.cart_items.values())
        discount = 0.05 * subtotal if subtotal > 5000 else 0
        delivery = 0 if subtotal > 1000 else 50
        coupon_discount = 50 if self.coupon_code == "NEW50" else 0
        total_before_gst = subtotal - discount + delivery - coupon_discount
        gst = 0.18 * total_before_gst
        final_total = total_before_gst + gst
        return round(final_total, 2)

    def checkout(self, payment_method):
        if not self.cart_items:
            raise ValueError("Cart is empty")
        if payment_method not in ["UPI", "Card", "Cash on Delivery"]:
            raise ValueError("Invalid payment method")
        for product, quantity in self.cart_items.values():
            product.reduce_stock(quantity)
        self.cart_items.clear()
        self.coupon_code = None
        return "Order placed successfully!"
