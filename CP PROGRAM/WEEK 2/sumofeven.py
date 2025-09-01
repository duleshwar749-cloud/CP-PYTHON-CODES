# Sum of all even numbers between 1 and A using for loop
A = int(input("Enter a positive integer: "))
total = 0
for i in range(2, A + 1, 2):   
    total += i
print("Sum of even numbers =", total)
