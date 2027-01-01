import sys
import unittest
from unittest.mock import patch

from calculator.payload import parse_payload


class PayloadTests(unittest.TestCase):
    def test_valid_bytes(self):
        self.assertEqual(parse_payload(b'{"num1":"2.5","num2":0}'),
                         {"num1": "2.5", "num2": 0})

    def test_malformed_input(self):
        for body in (b"", b"{", b"\xff", b"NaN", b"Infinity", b"-Infinity"):
            with self.subTest(body=body):
                with self.assertRaisesRegex(ValueError, "^Invalid JSON body$"):
                    parse_payload(body)

    def test_excessive_nesting(self):
        with patch("calculator.payload.json.loads", side_effect=RecursionError):
            with self.assertRaisesRegex(ValueError, "^Invalid JSON body$"):
                parse_payload(b"[]")

    def test_integer_over_decoder_limit(self):
        limit = getattr(sys, "get_int_max_str_digits", lambda: 0)()
        if not limit:
            self.skipTest("No integer digit limit configured")
        with self.assertRaisesRegex(ValueError, "^Invalid JSON body$"):
            parse_payload(b"9" * (limit + 1))
