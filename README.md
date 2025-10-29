🛒 Online Shopping Cart System
An object-oriented Python project that simulates a real-world online shopping cart like Amazon or Flipkart. It allows users to add/remove products, apply discounts and coupons, calculate totals with GST, and securely checkout.


Image Source: itsourcecode.com

📦 Features
Product Management: Add products with price and stock constraints.

Cart Operations: Add/remove items, enforce quantity limits, and validate stock.

Discounts & Coupons:

5% discount for orders above ₹5000

Free delivery for orders above ₹1000, else ₹50 charge

Coupon "NEW50" gives ₹50 off

GST Calculation: Adds 18% GST to final bill.

Secure Checkout: Validates payment method and updates stock.

User Interface: Console-based interaction with clear messages.

🧱 Class Structure
Product: Handles product details and stock updates.

ShoppingCart: Manages cart items, discounts, coupons, and checkout logic.

User: Represents a customer with a single active cart.

🚀 How to Run
1. Clone or Download the Project
Place all files in a folder named Shopping_cart_project:

Code
Shopping_cart_project/
├── product.py
├── cart.py
├── user.py
├── main.py
2. Open in VS Code
Open the folder in VS Code.

Open main.py.

3. Run the Project
Open terminal and run:

bash
python main.py
🧪 Example Workflow
python
# Adds 3 iPhones and 2 Earphones
# Applies coupon NEW50
# Calculates total with discount, delivery, GST
# Checks out with UPI
Expected output:

Code
🛒 Cart for Varshini:
iPhone 15 × 3 = ₹225000
Earphones × 2 = ₹1000
Total (with GST): ₹192660.0
Order placed successfully!

📦 Remaining Stock:
iPhone 15: 2
Earphones: 8
🛠️ Future Enhancements
Convert to Flask web app

Add user authentication

Integrate payment gateway simulation

Add unit tests with pytest

👩‍💻 Author
Varshini Gowda Full Stack Developer | Rotaract District 3182 Specialized in Python, Laravel, Tailwind CSS, and API integration.

Let me know if you'd like this README turned into a downloadable file or want help converting this into a web app or portfolio showcase!
