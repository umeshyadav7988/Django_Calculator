import unittest

from calculator.calculations import calculate_result


class CalculateResultTests(unittest.TestCase):
    def test_supported_operations(self):
        for operation, expected in [
            ("add", 15), ("subtract", 5), ("multiply", 50), ("divide", 2)
        ]:
            with self.subTest(operation=operation):
                self.assertEqual(calculate_result({
                    "num1": 10, "num2": 5, "operation": operation
                }), expected)

    def test_numeric_strings_remain_supported(self):
        self.assertEqual(calculate_result({
            "num1": "2.5", "num2": "-1", "operation": "add"
        }), 1.5)

    def test_non_object_body(self):
        for data in (None, [], "text", 42):
            with self.subTest(data=data):
                with self.assertRaisesRegex(ValueError, "JSON object"):
                    calculate_result(data)

    def test_missing_or_invalid_numbers(self):
        for invalid in (None, True, False, "", "abc", [], {}, float("nan"),
                        float("inf"), "-Infinity", 10 ** 400):
            with self.subTest(value=invalid):
                with self.assertRaisesRegex(ValueError, "num1 must be a finite number"):
                    calculate_result({
                        "num1": invalid, "num2": 2, "operation": "add"
                    })

    def test_missing_second_number(self):
        with self.assertRaisesRegex(ValueError, "num2 must be a finite number"):
            calculate_result({"num1": 1, "operation": "add"})

    def test_division_by_zero(self):
        for zero in (0, -0.0, "0"):
            with self.subTest(zero=zero):
                with self.assertRaisesRegex(ValueError, "Cannot divide by zero"):
                    calculate_result({
                        "num1": 2, "num2": zero, "operation": "divide"
                    })

    def test_invalid_operation(self):
        with self.assertRaisesRegex(ValueError, "Invalid operation"):
            calculate_result({"num1": 2, "num2": 3, "operation": "power"})

    def test_overflowing_result(self):
        with self.assertRaisesRegex(ValueError, "Result is not a finite number"):
            calculate_result({"num1": 1e308, "num2": 1e308, "operation": "multiply"})


if __name__ == "__main__":
    unittest.main()
