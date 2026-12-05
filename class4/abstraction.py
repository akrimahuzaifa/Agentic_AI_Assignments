from abc import ABC, abstractmethod

class ProcessPayment(ABC):

    @abstractmethod
    def processpayment():
        pass

class Paypal(ProcessPayment):

    def __init__(self, bal):
        self.bal = bal

    def processpayment():
        return f"payment process hogai"

paypal = Paypal(1000)
print(paypal.bal)