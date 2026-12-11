"""
3. ENCAPSULATION & ABSTRACTION
------------------------------
- Encapsulation: Hiding internal data and protecting it from accidental changes.
  `__pin` (double underscore) is name-mangled (private) so `u.__pin` raises an error.
- Abstraction: Hiding complexity and enforcing a contract using an Abstract Base Class (ABC).
  Any child class MUST implement every `@abstractmethod`.
"""

from abc import ABC, abstractmethod


# --- ENCAPSULATION ---
class User:
    def __init__(self, name: str, pin: int):
        self.name = name
        self.__pin = pin  # Private state

    def verify_pin(self, entered_pin: int) -> bool:
        return self.__pin == entered_pin


u = User("Rajat", 1234)
print("PIN valid?", u.verify_pin(1234))  # True


# --- ABSTRACTION ---
class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass


class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return 3.14 * self.radius * self.radius


c = Circle(5)
print("Circle area:", c.area())  # 78.5
