import math


class Circle:
    def __init__(self, radius=None, diameter=None):
        if radius is not None and diameter is not None:
            raise ValueError("Provide radius or diameter, not both.")

        if radius is not None:
            self.radius = radius
        elif diameter is not None:
            self.radius = diameter / 2
        else:
            self.radius = 1

        if self.radius < 0:
            raise ValueError("Radius cannot be negative.")

    # Create a circle using its diameter
    @classmethod
    def from_diameter(cls, diameter):
        return cls(diameter=diameter)

    # Calculate diameter
    @property
    def diameter(self):
        return self.radius * 2

    # Calculate area
    @property
    def area(self):
        return math.pi * self.radius ** 2

    # Display circle information
    def __str__(self):
        return (
            f"Circle: radius={self.radius}, "
            f"diameter={self.diameter}, area={self.area:.2f}"
        )

    def __repr__(self):
        return f"Circle(radius={self.radius})"

    # Add two circles
    def __add__(self, other):
        if not isinstance(other, Circle):
            return NotImplemented

        return Circle(radius=self.radius + other.radius)

    # Compare which circle is bigger
    def __gt__(self, other):
        if not isinstance(other, Circle):
            return NotImplemented

        return self.radius > other.radius

    # Check if circles are equal
    def __eq__(self, other):
        if not isinstance(other, Circle):
            return NotImplemented

        return self.radius == other.radius

    # Compare circles for sorting
    def __lt__(self, other):
        if not isinstance(other, Circle):
            return NotImplemented

        return self.radius < other.radius


# Create circles using radius
c1 = Circle(radius=5)
c2 = Circle(radius=10)

# Create a circle using diameter
c3 = Circle.from_diameter(20)
c4 = Circle(diameter=30)

# Display circles
print(c1)
print(c2)
print(c3)
print(c4)

# Query radius and diameter
print("Radius:", c1.radius)
print("Diameter:", c1.diameter)

# Calculate area
print("Area:", round(c1.area, 2))

# Add two circles
c5 = c1 + c2
print("Addition:", c5)

# Compare circles
print("Is c2 bigger than c1?", c2 > c1)
print("Are c2 and c3 equal?", c2 == c3)

# Sort circles
circles = [c4, c1, c3, c2]

sorted_circles = sorted(circles)

print("\nSorted circles:")
for circle in sorted_circles:
    print(circle)
