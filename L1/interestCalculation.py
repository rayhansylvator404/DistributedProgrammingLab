principal = float(input("Enter principal amount: "))
rate = float(input("Enter annual interest rate (e.g., 5, 6, 10): "))
time = float(input("Enter time in years: "))

if time<1 or rate>100 or principal<0:
    print("Invalid input")
    exit() 

interest = (principal * rate * time) / 100
print(f"Interest: {interest:.2f}")