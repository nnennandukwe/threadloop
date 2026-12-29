import unittest

from shipping import shipping_quote


class ShippingQuoteTest(unittest.TestCase):
    def test_quote_examples(self):
        cases = [
            ((1, 20), 27.0),
            ((4, 20), 87.0),
            ((5, 20), 97.0),
            ((5, 25), 112.5),
            ((1, 100), 100.0),
            ((6, 19.99), 107.95),
        ]
        for (quantity, price), expected in cases:
            with self.subTest(quantity=quantity, price=price):
                self.assertAlmostEqual(shipping_quote(quantity, price), expected, places=6)

    def test_rejects_non_positive_quantity(self):
        for quantity in (0, -1):
            with self.subTest(quantity=quantity):
                with self.assertRaises(ValueError):
                    shipping_quote(quantity, 20)


if __name__ == '__main__':
    unittest.main()