"""
2. DECORATORS IN OOPs (@property, @classmethod, @staticmethod)
--------------------------------------------------------------
What is a Decorator?
A decorator (`@something`) wraps a function/method to give it extra behavior
without changing its core code.
"""


class BankAccount:
    bank_name = "Global Bank"

    def __init__(self, owner: str, balance: float):
        self.owner = owner
        self._balance = balance  # `_balance` = convention for "internal/protected" state

    # @property (Getter): Lets you access a method like a normal variable (`acc.balance`)
    # Why? You can add validation/logic without changing how users read it.
    @property
    def balance(self) -> float:
        return self._balance

    # @balance.setter: Controls how `acc.balance = 500` updates `_balance`
    @balance.setter
    def balance(self, amount: float):
        if amount < 0:
            raise ValueError("Balance cannot be negative!")
        self._balance = amount

    # @classmethod: Takes `cls` (the class itself) instead of `self` (an object).
    # Why? Can read/modify class-level state or act as an alternative constructor.
    @classmethod
    def change_bank_name(cls, new_name: str):
        cls.bank_name = new_name

    # @staticmethod: Takes NEITHER `self` nor `cls`.
    # Why? A utility/helper function that belongs to the class logically,
    # but doesn't need object or class state.
    @staticmethod
    def is_valid_amount(amount: float) -> bool:
        return amount > 0


acc = BankAccount("Rajat", 1000)
print("Balance:", acc.balance)                         # Uses @property -> 1000
acc.balance = 1500                                     # Uses @balance.setter
print("Updated Balance:", acc.balance)                 # 1500
print("Valid 500?", BankAccount.is_valid_amount(500))  # True
