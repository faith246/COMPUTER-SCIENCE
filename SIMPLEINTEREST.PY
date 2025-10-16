# Input user data
principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the annual interest rate (%): "))
time = float(input("Enter the time period (in years): "))
# Compute Simple Interest
simple_interest = (principal * rate * time) / 100
total_amount = principal + simple_interest
# Display results
print(f"Simple Interest: {round(simple_interest, 2)}")
print(f"Total Amount Payable: {round(total_amount, 2)}")