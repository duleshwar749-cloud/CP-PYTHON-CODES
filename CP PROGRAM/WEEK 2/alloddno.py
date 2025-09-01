# Print all odd numbers from 1 to N using for loop
N = int(input("Enter a positive integer: "))
for i in range(1, N + 1, 2):   # start at 1, step = 2
    print(i, end=" ")
