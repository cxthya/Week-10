'''
Cinthya Calderon-Hernandez
CSMC 111
Spring 2026
Creating a Class
'''
#Used ChatGPT to write this code

#Created car class with basic stucture and display
class Car:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def display_info(self):
        return f"Car brand: {self.brand}, Top speed: {self.speed} mph"


def create_car(brand, speed):
    try:
        speed = float(speed)

        if speed <= 0:
            raise ValueError("Top speed must be greater than zero.")

        return Car(brand, speed)

    except ValueError as error:
        print(f"Could not create car: {error}")
        return None

#"Add show_car_details function with isinstance validation"
def show_car_details(car):
    try:
        if car is None:
            raise ValueError("No valid car object was provided.")

        if not isinstance(car, Car):
            raise ValueError("Invalid car object type.")

        print(car.display_info())

    except ValueError as error:
        print(f"Error showing car details: {error}")

#"Add run_demo function with valid and invalid test cases"
def run_demo():
    try:
        print("--- Testing Valid Car ---")
        car1 = create_car("Toyota", 89)
        show_car_details(car1)

        print("\n--- Testing Invalid Car (negative speed) ---")
        car2 = create_car("Honda", 75)
        show_car_details(car2)

        print("\n--- Testing Invalid Car (text speed) ---")
        car3 = create_car("Ford", "fast")
        show_car_details(car3)

    except Exception as error:
        print(f"Unexpected error in car demo: {error}")


if __name__ == "__main__":
    run_demo()