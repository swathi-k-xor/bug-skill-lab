import unittest

from mini_shop.cart import (
    LineItem,
    checkout_total,
    discount_amount,
    shipping_cost,
    subtotal,
)


class CartPricingTests(unittest.TestCase):
    def test_subtotal_multiplies_by_quantity(self):
        self.assertEqual(
            subtotal([LineItem(12.50, 2), LineItem(5.00, 3)]),
            40.00,
        )

    def test_discount_uses_percentage(self):
        self.assertEqual(discount_amount(100.00, 15), 15.00)

    def test_discount_rejects_out_of_range_percentages(self):
        for percent in (-1, 101):
            with self.subTest(percent=percent):
                with self.assertRaises(ValueError):
                    discount_amount(100.00, percent)

    def test_shipping_is_free_at_threshold(self):
        self.assertEqual(shipping_cost(50.00), 0.0)

    def test_shipping_is_charged_below_threshold(self):
        self.assertEqual(shipping_cost(49.99), 5.99)

    def test_checkout_applies_discount_shipping_and_tax(self):
        items = [LineItem(10.00, 2)]
        self.assertEqual(checkout_total(items, discount_percent=10, tax_rate=0.08), 25.91)

    def test_shipping_threshold_uses_pre_discount_subtotal(self):
        items = [LineItem(55.00, 1)]
        self.assertEqual(checkout_total(items, discount_percent=20), 44.00)


if __name__ == "__main__":
    unittest.main()
