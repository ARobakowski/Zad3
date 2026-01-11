import pytest

from main import OrderService, PaymentProcessor

def test_place_order_should_call_process_payment_once_with_correct_parameters(mocker):
    # --- ARRANGE (Przygotowanie) ---
    # Tworzymy mocka obiektu PaymentProcessor
    # spec=PaymentProcessor sprawia, że mock posiada tylko te metody, co oryginalna klasa
    mock_payment_processor = mocker.Mock(spec=PaymentProcessor)
    
    # Inicjalizujemy OrderService, wstrzykując mu nasz mock
    order_service = OrderService(mock_payment_processor)
    
    # Definiujemy, co mock ma zwrócić (opcjonalnie)
    mock_payment_processor.process_payment.return_value = True

    # --- ACT (Działanie) ---
    order_service.place_order(100.0, "USD")

    # --- ASSERT (Weryfikacja) ---
    # Sprawdzamy, czy metoda process_payment została wywołana:
    # 1. Dokładnie raz
    # 2. Z konkretnymi parametrami (100.0 i "USD")
    mock_payment_processor.process_payment.assert_called_once_with(100.0, "USD")