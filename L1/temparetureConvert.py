def ask_positive(label, allow_zero=False):
    while True:
        raw = input(f"{label}: ").strip()
        try:
            val = float(raw)
        except ValueError:
            print("Enter valid number.")
            continue

        if val < 0 or (val == 0 and not allow_zero):
            print("Enter valid positive number.")
            continue

        return val


principal = ask_positive("Principal")
rate = ask_positive("Annual rate (%)", allow_zero=True)
years = ask_positive("Time (years)")

interest = (principal * rate * years) / 100
print(f"Interest: {interest:.2f}")
