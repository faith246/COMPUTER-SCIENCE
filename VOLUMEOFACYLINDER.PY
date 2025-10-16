import math
# Input values
radius = float(input("Enter the radius of the cylinder: "))
height = float(input("Enter the height of the cylinder: "))
# Compute volume
volume = math.pi * (radius ** 2) * height
# Display result
print(f"The volume of the cylinder is {round(volume, 2)} cubic units.")