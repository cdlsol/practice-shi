from dataclasses import dataclass, field
from enum import Enum

@dataclass
class Product:
    product_name: str
    product_price: float

class Discount(Enum):
    NONE = 0.0
    EMPLOYEE_DISC = 0.20
    FREQUENT_CUSTOMER_DISC = 0.10
    PREMIUM_CUSTOMER_DISC = 0.15

class CustomerType(Enum):
    REGULAR = "Regular"
    EMPLOYEE = "Employee"
    FREQUENT = "Frequent"
    PREMIUM = "Premium"

@dataclass
class Customer:
    name: str
    customer_type: CustomerType
    discount: Discount = field(default=Discount.NONE)

    def __post_init__(self) -> None:
            discount_map = {
                CustomerType.REGULAR: Discount.NONE,
                CustomerType.EMPLOYEE: Discount.EMPLOYEE_DISC,
                CustomerType.FREQUENT: Discount.FREQUENT_CUSTOMER_DISC,
                CustomerType.PREMIUM: Discount.PREMIUM_CUSTOMER_DISC,
            }
            self.discount = discount_map.get(self.customer_type, Discount.NONE)
        
    def get_customer_discount(self) -> Discount:
        return self.discount

    def display_customer_type(self) -> None:
        print(f"Hi, {self.name}. \nYour Customer Status is: '{self.customer_type.value}'\n")

@dataclass
class ShoppingCart():
    customer: Customer
    cart_products: dict[str,float] = field(default_factory=dict)
    cart_total: float = field(default_factory=float)

    def display_customer_cart_init(self) -> None:
        print(f"~~Cart initialized for {self.customer.name}~~\n")

    def add_product(self, product: Product) -> None:
        self.cart_products[product.product_name] = product.product_price
        print(f"-{product.product_name} has been added to your Cart.")
    
    def remove_product(self, product: Product) -> None:
        self.cart_products.pop(product.product_name)
        print(f"-{product.product_name} has been removed from your Cart.")

    def display_cart(self) -> None:
        print(f"->Current Cart Items: {self.cart_products}\n")

    def display_total_cart_value(self) -> None:
        print(f"->Current Cart total is: ${self.cart_total}\n------------------------------\n")

    def calculate_total_cart_value(self) -> float:
        self.cart_total = sum(v for v in self.cart_products.values())
        return self.cart_total
    
    def apply_discount(self) -> float:
        if self.customer.customer_type == CustomerType.REGULAR:
            print("No applied discounts\n")
            return self.cart_total

        discount = self.customer.get_customer_discount()
        calculated_discount = discount.value * self.cart_total
        self.cart_total -= calculated_discount
        print(f"{discount.name} applied - You received %{(discount.value * 100):.0f} off!\n")
        print(f"New Total Payment Due: ${self.cart_total}\n")
        return self.cart_total

    def calculate_checkout(self, payment: float) -> float:
        return round(abs(self.cart_total - payment), 2)

    def checkout(self, payment: float) -> None:
        print("---Checkout Initiated---")
        print(f"Total Payment Due: ${self.cart_total}")

        if payment < self.cart_total or payment <= 0:
            payment_short = self.calculate_checkout(payment)
            print(f"Payment incomplete! - You are missing: ${payment_short}")
            raise ValueError

        self.apply_discount()
        print(f"Your Payment: ${payment}")
        change = self.calculate_checkout(payment)
        self.cart_total = 0
        print(f"Payment successful! - Thanks for your purchase. \nYour change is: ${change}")        


if __name__ == "__main__":

    customer_1 = Customer("Customer1", CustomerType.REGULAR)
    customer_1.display_customer_type()
    cart_1 = ShoppingCart(customer_1)
    cart_1.display_customer_cart_init()

    product_a = Product("Apple", 25.2)
    product_b = Product("Banana", 26.2)
    product_c = Product("Onion", 27.2)
    product_d = Product("Dr. Pepper", 30.0)

    cart_1.add_product(product_a)
    cart_1.add_product(product_b)
    cart_1.add_product(product_d)
    cart_1.display_cart()
    cart_1.calculate_total_cart_value()
    cart_1.display_total_cart_value()

    cart_1.remove_product(product_a)
    cart_1.display_cart()
    cart_1.calculate_total_cart_value()
    cart_1.display_total_cart_value()

    cart_1.add_product(product_c)
    cart_1.display_cart()
    cart_1.calculate_total_cart_value()
    cart_1.display_total_cart_value()

    cart_1.checkout(100)