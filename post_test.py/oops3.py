from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass

    @abstractmethod
    def receipt(self):
        pass

class GPay(Payment):
    def pay(self):
        print("Payment made successfully using Google Pay.")

    def receipt(self):
        print("Generating GPay digital receipt...\n")

class CreditCard(Payment):
    def pay(self):
        print("Payment made successfully using Credit Card.")

    def receipt(self):
        print("Generating Credit Card transaction receipt...\n")

# Creating objects and calling methods
gpay = GPay()
gpay.pay()
gpay.receipt()

cc = CreditCard()
cc.pay()
cc.receipt()