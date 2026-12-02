# Multiplication Tables Using Nested Loops

print("MULTIPLICATION TABLES FROM 1 TO 10\n")

print("     ", end="")

for j in range(1, 11):
    print(f"{j:4}", end="")

print("\n" + "-" * 45)

for i in range(1, 11):
    print(f"{i:3} |", end="")

    for j in range(1, 11):
        print(f"{i * j:4}", end="")

    print()