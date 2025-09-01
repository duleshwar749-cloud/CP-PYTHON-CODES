# Program to print natural numbers from 1 to N
N = int(input("Enter a positive integer: "))
for i in range(1, N + 1):
    print(i, end=" ")





   # Print all even numbers from 1 to N using for loop

N = int(input("Enter a positive integer: "))

for i in range(2, N + 1, 2):   # start at 2, step = 2
    print(i, end=" ")
