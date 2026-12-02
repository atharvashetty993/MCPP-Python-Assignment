# Main Program Using mymath Module

import mymath

while True:
    print("\n===== MATHEMATICAL OPERATIONS =====")
    print("1. Factorial")
    print("2. Prime Number Check")
    print("3. Reverse Number")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "4":
        print("Program closed.")
        break

    if choice in ["1", "2", "3"]:
        try:
            num = int(input("Enter a number: "))

            if choice == "1":
                print("Factorial:", mymath.factorial(num))

            elif choice == "2":
                if mymath.is_prime(num):
                    print(num, "is a prime number.")
                else:
                    print(num, "is not a prime number.")

            elif choice == "3":
                print("Reversed number:",
                      mymath.reverse_number(num))

        except ValueError as error:
            print("Error:", error)

    else:
        print("Invalid choice!")