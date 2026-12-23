'''This a python program using OOP concept to make a discount calculator to allow user to
    get best price by reviewing all discount types which user can get
'''

from abc import ABC, abstractmethod
# define the structure of product and price
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f'{self.name} - ${self.price:.2f}'
#Creating an abstract class (parent class) which allows to define all discount types and methods(sub class)
#  follow strict methods in order make the simple
class DiscountStrategy(ABC):
    @abstractmethod
    def is_applicable(self, product, user_tier):
        pass

    @abstractmethod
    def apply_discount(self, product):
        pass
# Discount type by Percentage i.e a stategy(Child-class)
class PercentageDiscount(DiscountStrategy):
    def __init__(self, percent):
        self.percent = percent

    def is_applicable(self, product, user_tier):
        return self.percent <= 70

    def apply_discount(self, product):
        return product.price * (1 - self.percent / 100)
# Discount type by Fixed Amount i.e a stategy(Child-class)
class FixedAmountDiscount(DiscountStrategy):
    def __init__(self, amount):
        self.amount = amount

    def is_applicable(self, product, user_tier):
        return product.price * 0.9 > self.amount

    def apply_discount(self, product):
        return product.price - self.amount
# Discount type by User_tier i.e a stategy(Child-class)
class PremiumUserDiscount(DiscountStrategy):
    def is_applicable(self, product, user_tier):
        return user_tier.lower() == 'premium'

    def apply_discount(self, product):
        return product.price * 0.8
#Engine to choose the best discount type and price for the customer
class DiscountEngine:
    def __init__(self, strategies):
        self.strategies = strategies

    def calculate_best_price(self, product, user_tier):
        prices = [product.price]

        for strategy in self.strategies:
            if strategy.is_applicable(product, user_tier):
                discounted = strategy.apply_discount(product)
                prices.append(discounted)
        return min(prices)

if __name__ == '__main__':
    product = Product('Wireless Mouse', 50.0)
    user_tier = 'Premium'

    strategies = [
        PercentageDiscount(10),
        FixedAmountDiscount(5),
        PremiumUserDiscount()
    ]

    engine = DiscountEngine(strategies)
    best_price = engine.calculate_best_price(product, user_tier)
print(f'Best price for {product.name} for {user_tier} user: ${best_price:.2f}')    