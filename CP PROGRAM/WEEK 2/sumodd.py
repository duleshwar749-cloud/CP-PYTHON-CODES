# Sum of all odd numbers between 1 and A using for loop
A = int(input("Enter a positive integer: "))
total = 0
for i in range(1, A + 1, 2):   # step = 2 gives only odd numbers
    total += i
print("Sum of odd numbers =", total)
