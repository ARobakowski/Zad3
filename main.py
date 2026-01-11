class PaymentProcessor:
    def process_payment(self, amount: float, currency: str) -> bool:
        pass


class OrderService:
    def __init__(self, payment_processor: PaymentProcessor):
        self._payment_processor = payment_processor
    def place_order(self, amount: float, currency: str) -> bool:
        return self._payment_processor.process_payment(amount, currency)