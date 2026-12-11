"""
1. CLASS, OBJECT, CONSTRUCTOR (__init__), `self`, & STATE
---------------------------------------------------------
- Class: A blueprint/template (e.g., a Car design).
- Object: A real thing created from that blueprint (e.g., your specific red BMW).
- Why use it? Groups related data (state) and actions (methods) together cleanly.

- State: The data/variables stored inside a class or object.
  1) Class Variable: Shared by ALL objects of the class.
  2) Instance Variable: Unique to EACH object (defined inside `__init__`).

- Constructor (`__init__`): Runs AUTOMATICALLY when you create an object, to set its initial state.
- `self`: Refers to the current object being created or used.
"""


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


car1 = Car("BMW", "Red")
car2 = Car("Honda", "Blue")
print(car1.drive())  # The Red BMW is driving on 4 wheels.
print(car2.drive())  # The Blue Honda is driving on 4 wheels.
