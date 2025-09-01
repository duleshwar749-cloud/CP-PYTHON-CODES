# Sum of natural numbers from 1 to N using for loop
N = int(input("Enter a positive integer: "))
total = 0
for i in range(1, N + 1):
    total += i
print("Sum =", total)
