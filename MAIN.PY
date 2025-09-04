# Simple Billing System

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class BillingSystem:
    def __init__(self):
        self.products = []
        self.total = 0

    def add_product(self, product, quantity):
        self.products.append((product, quantity))
        self.total += product.price * quantity

    def generate_bill(self):
        print("\n----- BILL -----")
        for product, quantity in self.products:
            print(f"{product.name} x {quantity} = ${product.price * quantity:.2f}")
        tax = self.total * 0.05  # 5% tax
        final_total = self.total + tax
        print(f"Subtotal: ${self.total:.2f}")
        print(f"Tax (5%): ${tax:.2f}")
        print(f"Total: ${final_total:.2f}")
        print("----------------")

# Example Usage
if __name__ == "__main__":
    billing = BillingSystem()
    
    while True:
        name = input("Enter product name (or 'done' to finish): ")
        if name.lower() == "done":
            break
        price = float(input("Enter product price: "))
        quantity = int(input("Enter quantity: "))
        product = Product(name, price)
        billing.add_product(product, quantity)
    
    billing.generate_bill()
