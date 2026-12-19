# TODO: Product(product_code, name, stock=0) stores all three values
from abc import abstractmethod, ABC

class InsufficientStockError(Exception):
    ...

class NegativeQuantityError(Exception):
    ...

class Product(ABC):

    def __init__(self, product_code, name, stock=0):
        self.product_code = product_code
        self.name = name
        self._stock = stock

# TODO: restock(quantity) adds to stock
    def restock(self, quantity):
        if quantity < 0:
            raise NegativeQuantityError()
        self._stock += quantity

# TODO: sell(quantity) takes from stock
    def sell(self, quantity):
        if quantity > self._stock:
            raise InsufficientStockError()
        if quantity < 0:
            raise NegativeQuantityError()
        self._stock -= quantity


# TODO: rename(new_name) raises ValueError for a blank name, then saves the stripped name
    def rename(self, new_name):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")
        self.name = new_name.strip()

    @abstractmethod
    def calculate_fee(self):
        raise NotImplementedError

class PhysicalProduct(Product):
    def __init__(self, product_code, name, stock, weight = 1.0):
        super().__init__(product_code, name, stock)
        self.weight = weight

    def calculate_fee(self):
        weight = 50 + 20 * self.weight * self._stock

class DigitalProduct(Product):
    def calculate_fee(self):
        return 0

# TODO: __str__ returns "P001 Keyboard (10)"
    def __str__(self):
        ...
        return f"Product: {self.product_code} , {self.name} , {self._stock} "

# TODO: Product("P001", "Keyboard", 10)
keyboard = Product("P001", "Keyboard", 10)

# TODO: Product("P002", "Mouse", 25)
mouse = Product("P002", "Mouse", 25)

keyboard.sell(3)
keyboard.restock(5)
keyboard.rename("Mech Keyboard")

print(keyboard)
print(mouse)

