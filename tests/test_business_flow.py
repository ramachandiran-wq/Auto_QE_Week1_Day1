import unittest
from decimal import Decimal

from sample_business_flow import Inventory, Order, OrderItem, process_order


class BusinessFlowTests(unittest.TestCase):
    def setUp(self):
        self.inventory = Inventory({"COFFEE": 5, "MUG": 2})

    def test_successful_order_is_confirmed_and_stock_is_reserved(self):
        order = Order(
            "ORD-1",
            "Acme Cafe",
            (
                OrderItem("COFFEE", 2, Decimal("10.00")),
                OrderItem("MUG", 1, Decimal("5.50")),
            ),
        )

        result = process_order(order, self.inventory)

        self.assertEqual(result.status, "CONFIRMED")
        self.assertEqual(result.total, Decimal("25.50"))
        self.assertEqual(result.shipment.shipment_id, "SHIP-ORD-1")
        self.assertEqual(self.inventory.available, {"COFFEE": 3, "MUG": 1})

    def test_non_positive_quantity_is_rejected_without_stock_change(self):
        order = Order(
            "ORD-2",
            "Acme Cafe",
            (OrderItem("COFFEE", 0, Decimal("10.00")),),
        )

        with self.assertRaisesRegex(ValueError, "must be positive"):
            process_order(order, self.inventory)

        self.assertEqual(self.inventory.available, {"COFFEE": 5, "MUG": 2})

    def test_insufficient_stock_is_rejected_without_partial_reservation(self):
        order = Order(
            "ORD-3",
            "Acme Cafe",
            (
                OrderItem("COFFEE", 2, Decimal("10.00")),
                OrderItem("MUG", 3, Decimal("5.50")),
            ),
        )

        with self.assertRaisesRegex(ValueError, "Insufficient inventory"):
            process_order(order, self.inventory)

        self.assertEqual(self.inventory.available, {"COFFEE": 5, "MUG": 2})


if __name__ == "__main__":
    unittest.main()
