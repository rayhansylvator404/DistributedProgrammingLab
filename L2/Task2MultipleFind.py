def ask_int(label):
    while True:
        raw = input(f"{label}: ").strip()
        try:
            return int(raw)
        except ValueError:
            print("Enter valid integer (no decimals or letters).")


x = ask_int("Enter x")
y = ask_int("Enter y")

if x == 0:
    print("Enter valid x (0 cannot be used as step/divisor).")
elif x > 0 and y <= x:
    print("No multiples of x less than y.")
else:
    for num in range(x, y, x):
        print(num)