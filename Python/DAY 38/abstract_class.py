from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class UPI(Payment):

    def pay(self, amount):
        print("Paid using UPI:", amount)


class Card(Payment):

    def pay(self, amount):
        print("Paid using Card:", amount)


p1 = UPI()
p2 = Card()

p1.pay(2000)
p2.pay(5000)

# Output:

# Paid using UPI: 2000
# Paid using Card: 5000
