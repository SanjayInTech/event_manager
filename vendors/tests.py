from django.test import TestCase
from .models import Vendor
from decimal import Decimal

class VendorLocalizationTest(TestCase):
    def setUp(self):
        Vendor.objects.create(
            name="Test Vendor",
            category="catering",
            price=Decimal('5000'),
            rating=4.5
        )

    def test_vendor_price_in_inr(self):
        vendor = Vendor.objects.get(name="Test Vendor")
        self.assertEqual(vendor.price, Decimal('5000'))
