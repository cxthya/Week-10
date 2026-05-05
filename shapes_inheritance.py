'''
Cinthya Calderon-Hernandez
CSMC 111
Spring 2026
Shapes
'''

#Used ChaptGPT

class Shape:
    def area(self):
        raise NotImplementedError("Subclasses must implement area()")


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        try:
            radius = float(self.radius)

            if radius <= 0:
                raise ValueError("Radius must be greater than zero.")

            return 3.14 * radius * radius

        except ValueError as error:
            print(f"Circle error: {error}")
            return None


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        try:
            width = float(self.width)
            height = float(self.height)

            if width <= 0 or height <= 0:
                raise ValueError("Width and height must be greater than zero.")

            return width * height

        except ValueError as error:
            print(f"Rectangle error: {error}")
            return None


# Demonstration
circle = Circle(5)
rectangle = Rectangle(10, 5)

circle_area = circle.area()
rectangle_area = rectangle.area()

if circle_area is not None:
    print(f"Circle Area: {circle_area}")

if rectangle_area is not None:
    print(f"Rectangle Area: {rectangle_area}")