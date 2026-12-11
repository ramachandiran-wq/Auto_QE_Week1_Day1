"""A dependency-free sample order-to-fulfilment business flow."""

from dataclasses import dataclass, field
from decimal import Decimal
from typing import Dict, Iterable


@dataclass(frozen=True)
class OrderItem:
    sku: str
    quantity: int
    unit_price: Decimal


@dataclass(frozen=True)
class Order:
    order_id: str
    customer: str
    items: tuple[OrderItem, ...]


@dataclass
class Inventory:
    available: Dict[str, int] = field(default_factory=dict)

    def reserve(self, items: Iterable[OrderItem]) -> None:
        requested: Dict[str, int] = {}
        for item in items:
            if item.quantity <= 0:
                raise ValueError(f"Quantity for {item.sku} must be positive")
            if item.unit_price < 0:
                raise ValueError(f"Unit price for {item.sku} cannot be negative")
            requested[item.sku] = requested.get(item.sku, 0) + item.quantity

        for sku, quantity in requested.items():
            if self.available.get(sku, 0) < quantity:
                raise ValueError(f"Insufficient inventory for {sku}")

        # Reserve only after all items pass validation.
        for sku, quantity in requested.items():
            self.available[sku] -= quantity


@dataclass(frozen=True)
class Shipment:
    shipment_id: str
    order_id: str
    status: str = "READY"


@dataclass(frozen=True)
class OrderResult:
    order_id: str
    status: str
    total: Decimal
    shipment: Shipment


def calculate_total(items: Iterable[OrderItem]) -> Decimal:
    total = sum(
        (item.unit_price * item.quantity for item in items),
        start=Decimal("0.00"),
    )
    return total.quantize(Decimal("0.01"))


def process_order(order: Order, inventory: Inventory) -> OrderResult:
    """Validate, reserve stock, confirm the order, and prepare its shipment."""
    if not order.order_id.strip():
        raise ValueError("Order ID is required")
    if not order.customer.strip():
        raise ValueError("Customer name is required")
    if not order.items:
        raise ValueError("An order must contain at least one item")

    inventory.reserve(order.items)
    total = calculate_total(order.items)
    shipment = Shipment(
        shipment_id=f"SHIP-{order.order_id}",
        order_id=order.order_id,
    )
    return OrderResult(
        order_id=order.order_id,
        status="CONFIRMED",
        total=total,
        shipment=shipment,
    )


def main() -> None:
    inventory = Inventory({"COFFEE": 10, "MUG": 5})
    order = Order(
        order_id="ORD-1001",
        customer="Acme Cafe",
        items=(
            OrderItem("COFFEE", 2, Decimal("12.50")),
            OrderItem("MUG", 1, Decimal("8.00")),
        ),
    )
    result = process_order(order, inventory)

    print("Sample business flow completed")
    print(f"Order: {result.order_id} ({result.status})")
    print(f"Customer: {order.customer}")
    print(f"Total: ${result.total:.2f}")
    print(f"Shipment: {result.shipment.shipment_id} ({result.shipment.status})")
    print(f"Remaining inventory: {inventory.available}")


if __name__ == "__main__":
    main()
