a, b = 20, 40  # Example inputs

while b != 0:
    remainder = a % b
    a = b
    b = remainder

print("GCD:", a)  # Output: GCD: 20
