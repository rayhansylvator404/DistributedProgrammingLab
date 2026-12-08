while True:
    text = input("Enter an integer: ").strip()
    try:
        num = int(text)
        break
    except ValueError:
        print("Enter valid integer (no decimals or letters).")

if num % 2 == 0:
    print("Even")
else:
    print("Odd")