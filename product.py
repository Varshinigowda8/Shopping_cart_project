class Product:
    def __init__(self, product_id, name, price, stock_quantity):
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock_quantity = stock_quantity

    def reduce_stock(self, quantity):
        if quantity > self.stock_quantity:
            raise ValueError("Not enough stock")
        self.stock_quantity -= quantity
