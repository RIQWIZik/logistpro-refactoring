"""Автоматические тесты для модуля расчёта стоимости доставки LogistPro."""

import unittest
from LogistPro2024 import calc_delivery, calculate, format_result


class TestDeliveryCalculator(unittest.TestCase):
    """Тестирование расчёта стоимости доставки и граничных случаев."""

    def test_examples_from_specification(self):
        """Проверка всех 7 контрольных примеров из таблицы задания."""
        cases = [
            ({"distance": 5, "weight": 0.5, "type": "standard"}, 300.00),
            ({"distance": 25, "weight": 3, "type": "express"}, 675.00),
            (
                {
                    "distance": 150,
                    "weight": 25,
                    "type": "same_day",
                    "fragile": True,
                    "value": 10000,
                },
                2850.00,
            ),
            ({"distance": 10, "weight": 1, "type": "standard"}, 300.00),
            ({"distance": 50, "weight": 5, "type": "standard"}, 450.00),
            ({"distance": 100, "weight": 20, "type": "standard"}, 800.00),
            ({"distance": 0, "weight": 0, "type": "standard"}, 300.00),
        ]
        for order_data, expected_cost in cases:
            with self.subTest(order=order_data):
                self.assertEqual(calc_delivery(order_data), expected_cost)

    def test_insurance_cap_and_zero_value(self):
        """Проверка максимального лимита страховки (500 руб.) и нулевой ценности."""
        high_value_order = {"distance": 10, "weight": 1, "value": 100000}
        # База 200 + страховка 500 (ограничена лимитом) = 700
        self.assertEqual(calc_delivery(high_value_order), 700.00)

        negative_value_order = {"distance": 10, "weight": 1, "value": -500}
        self.assertIsNone(calc_delivery(negative_value_order))

    def test_invalid_inputs(self):
        """Проверка некорректных входных данных и граничных ошибок."""
        invalid_cases = [
            None,
            "not a dict",
            {},
            {"distance": 10},
            {"weight": 5},
            {"distance": -1, "weight": 5},
            {"distance": 10, "weight": -2},
            {"distance": "10", "weight": 5},
            {"distance": True, "weight": 5},
        ]
        for bad_data in invalid_cases:
            with self.subTest(bad_data=bad_data):
                self.assertIsNone(calc_delivery(bad_data))

    def test_backward_compatibility_and_formatting(self):
        """Проверка псевдонима calculate() и форматирования результата."""
        order = {"distance": 50, "weight": 5, "type": "standard"}
        self.assertEqual(calculate(order), 450.00)
        self.assertEqual(format_result(450.00), "450.0 rub")
        self.assertEqual(format_result(None), "error: invalid input")


if __name__ == "__main__":
    unittest.main()
