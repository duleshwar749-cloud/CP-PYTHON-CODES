# Count digits of a number using loop
N = int(input("Enter an integer: "))
count = 0
num = N
if N == 0:
    count = 1
else:
    while num > 0:
        count += 1
        num //= 10   
print("Number of digits =", count)
