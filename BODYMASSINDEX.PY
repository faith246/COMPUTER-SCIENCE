# Input user data
weight = float(input("Enter your weight in kilograms: "))
height = float(input("Enter your height in meters: "))
# Compute BMI
bmi = weight / (height ** 2)
# Display BMI result
print(f"Your BMI is: {round(bmi, 2)}")
# Evaluate BMI category
if bmi < 18.5:
 print("Category: Underweight")
elif bmi < 25:
 print("Category: Normal weight")
elif bmi < 30:
 print("Category: Overweight")
else:
 print("Category: Obese")