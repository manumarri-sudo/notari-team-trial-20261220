import unittest

from src.billing.checkout import checkout_total

class CheckoutTest(unittest.TestCase):
    def test_service_fee_is_unchanged(self):
        self.assertEqual(checkout_total(1000), 1250)
        self.assertEqual(checkout_total(0), 250)
