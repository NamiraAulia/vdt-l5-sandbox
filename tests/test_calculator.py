import unittest

from app.calculator import calculate_discount, divide


class TestCalculator(unittest.TestCase):
    def test_divide_normal(self) -> None:
        self.assertEqual(divide(10, 2), 5.0)

    def test_divide_by_zero_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_divide_by_zero_float_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            divide(1.5, 0.0)

    def test_divide_with_empty_input_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            divide(None, 2)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            divide(2, None)  # type: ignore[arg-type]

    def test_calculate_discount(self) -> None:
        self.assertEqual(calculate_discount(100.0, 20.0), 80.0)
        self.assertEqual(calculate_discount(50.0, 0.0), 50.0)


if __name__ == "__main__":
    unittest.main()
