"""
OOPs (Object-Oriented Programming) Basics for Interview Preparation
Explained in simple language: What it is, Why we use it, and Syntax.
"""

from abc import ABC, abstractmethod


# =====================================================================
# 1. CLASS, OBJECT, CONSTRUCTOR (__init__), & STATE
# =====================================================================
# - Class: A blueprint/template (e.g., a Car design).
# - Object: A real thing created from that blueprint (e.g., your specific red BMW).
# - Why use it? Groups related data (state) and actions (methods) together cleanly.
#
# - State: The data/variables stored inside a class or object.
#   1) Class Variable: Shared by ALL objects of the class.
#   2) Instance Variable: Unique to EACH object (defined inside `__init__`).
#
# - Constructor (`__init__`): A special method that runs AUTOMATICALLY when you create an object.
#   Why? To set up the initial state (values) of the object.
# - `self`: Refers to the current object being created or used.

class Car:
    # Class variable (shared by all Car objects)
    wheels = 4

    # Constructor: runs automatically when you call Car("BMW", "Red")
    def __init__(self, brand: str, color: str):
        # Instance variables (unique state for each object)
        self.brand = brand
        self.color = color

    # Instance method: uses `self` to access/modify this object's state
    def drive(self) -> str:
        return f"The {self.color} {self.brand} is driving on {self.wheels} wheels."


# Creating objects (instances)
car1 = Car("BMW", "Red")
car2 = Car("Honda", "Blue")
print(car1.drive())  # The Red BMW is driving on 4 wheels.
print(car2.drive())  # The Blue Honda is driving on 4 wheels.


# =====================================================================
# 2. DECORATORS IN OOPs (@classmethod, @staticmethod, @property)
# =====================================================================
# What is a Decorator?
# A decorator (`@something`) wraps a function/method to give it extra behavior
# without changing its core code.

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
print("Balance:", acc.balance)                # Uses @property -> 1000
acc.balance = 1500                            # Uses @balance.setter
print("Valid 500?", BankAccount.is_valid_amount(500))  # True


# =====================================================================
# 3. THE 4 PILLARS OF OOPs (Quick Interview Summary)
# =====================================================================

# --- A. ENCAPSULATION (Hiding internal data & protecting it) ---
# `__pin` (double underscore) is name-mangled (private) so it can't be accessed directly as `u.__pin`.
class User:
    def __init__(self, name: str, pin: int):
        self.name = name
        self.__pin = pin  # Private state

    def verify_pin(self, entered_pin: int) -> bool:
        return self.__pin == entered_pin


# --- B. INHERITANCE (Reusing code from a parent class) ---
# Child class inherits attributes & methods from Parent class.
class Animal:
    def __init__(self, name: str):
        self.name = name

    def speak(self) -> str:
        return "Some sound"


class Dog(Animal):
    def __init__(self, name: str, breed: str):
        super().__init__(name)  # `super()` calls the Parent's `__init__`
        self.breed = breed

    # --- C. POLYMORPHISM (Same method name, different behavior) ---
    # Dog overrides `speak()` from Animal with its own version.
    def speak(self) -> str:
        return f"{self.name} says Woof!"


dog = Dog("Buddy", "Labrador")
print(dog.speak())  # Buddy says Woof!


# --- D. ABSTRACTION (Hiding complexity, enforcing a contract) ---
# An Abstract Base Class (ABC) cannot be instantiated directly.
# Any child class MUST implement every `@abstractmethod`.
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
