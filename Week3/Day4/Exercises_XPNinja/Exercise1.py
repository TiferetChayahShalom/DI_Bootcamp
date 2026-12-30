# Temperature

from abc import ABC, abstractmethod

class Temperature(ABC):
    def __init__(self, value):
        self.value = value

    @abstractmethod
    def to_celsius(self):
        pass

    @classmethod
    @abstractmethod
    def from_celsius(cls, value):
        pass

    def convert_to(self, temperature_class):
        celsius_value = self.to_celsius()
        return temperature_class.from_celsius(celsius_value)

    def __str__(self):
        return f"{self.value} degrees"



class Celsius(Temperature):
    def to_celsius(self):
        return self.value

    @classmethod
    def from_celsius(cls, value):
        return cls(value)



class Kelvin(Temperature):
    def to_celsius(self):
        return self.value - 273.15

    @classmethod
    def from_celsius(cls, value):
        return cls(value + 273.15)



class Fahrenheit(Temperature):
    def to_celsius(self):
        return (self.value - 32) * 5 / 9

    @classmethod
    def from_celsius(cls, value):
        return cls((value * 9 / 5) + 32)



# Testing
c = Celsius(25)
k = c.convert_to(Kelvin)
f = c.convert_to(Fahrenheit)

print("Celsius:", c.value)
print("Kelvin:", round(k.value, 2))
print("Fahrenheit:", round(f.value, 2))
