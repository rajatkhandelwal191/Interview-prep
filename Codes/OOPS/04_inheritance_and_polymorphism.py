"""
4. INHERITANCE & POLYMORPHISM
-----------------------------
- Inheritance: Child class reuses attributes & methods from a Parent class.
  `super()` calls the Parent class's method (commonly `__init__`).
- Polymorphism: Same method name, different behavior depending on the object.
  (Method overriding: `Dog` overrides `speak()` from `Animal`.)
"""


class Animal:
    def __init__(self, name: str):
        self.name = name

    def speak(self) -> str:
        return "Some sound"


class Dog(Animal):
    def __init__(self, name: str, breed: str):
        super().__init__(name)  # Calls Animal.__init__(name)
        self.breed = breed

    # Polymorphism: overrides Animal.speak()
    def speak(self) -> str:
        return f"{self.name} says Woof!"


class Cat(Animal):
    def speak(self) -> str:
        return f"{self.name} says Meow!"


animals = [Dog("Buddy", "Labrador"), Cat("Whiskers")]
for a in animals:
    print(a.speak())
# Buddy says Woof!
# Whiskers says Meow!
