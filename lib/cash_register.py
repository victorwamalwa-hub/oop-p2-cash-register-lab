#!/usr/bin/env python3

class CashRegister:
    """Simulates an e-commerce cash register."""

    def __init__(self, discount=0):
        self.discount = discount
        self.total = 0
        self.items = []
        self._last_transaction = 0  # amount added to total by the most recent add_item

    def add_item(self, title, price, quantity=1):
        """Add an item (optionally multiple) to the register."""
        amount = price * quantity
        self.total += amount
        self._last_transaction = amount
        for _ in range(quantity):
            self.items.append(title)

    def apply_discount(self):
        """Apply the discount percentage to the total."""
        if self.discount == 0:
            print("There is no discount to apply.")
            return
        self.total = self.total * (1 - self.discount / 100)
        # format: drop trailing .0 so 800.0 → 800
        if self.total == int(self.total):
            formatted = int(self.total)
        else:
            formatted = self.total
        print(f"After the discount, the total comes to ${formatted}.")

    def void_last_transaction(self):
        """Remove the most recent transaction from the total."""
        self.total -= self._last_transaction
        self.total = round(self.total, 2)  # avoid floating-point drift
        self._last_transaction = 0
