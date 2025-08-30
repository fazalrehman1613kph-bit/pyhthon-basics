# functions.py

# 1. A simple function that prints a greeting
def greet(name):
    """This function greets the user by name."""
    print("Asalaam walikum,", name, "!")

# 2. A function that calculates a value and RETURNS it
def calculate_area(length, width):
    """Calculates the area of a rectangle."""
    area = length * width
    return area # Sends the result back

# 3. A function with a default parameter
def introduce(name, city="Rawalpindi"):
    """Introduces someone, defaulting to Rawalpindi."""
    print("Hello, I'm", name, "from", city)

print("--- Calling greet() ---")
greet("Bilal") # Calls the function with "Bilal" as the 'name' parameter

print("\n--- Calling calculate_area() ---")
my_area = calculate_area(5, 10) # Captures the returned value
print("The area is:", my_area)

print("\n--- Calling introduce() ---")
introduce("Fatima", "Lahore")
introduce("Ahmed") # Uses the default city