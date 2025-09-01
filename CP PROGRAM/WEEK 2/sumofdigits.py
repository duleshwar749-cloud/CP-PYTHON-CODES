# Sum of digits of a number using loop
N = int(input("Enter an integer: "))
total = 0
num = N
while num > 0:
    digit = num % 10      
    total += digit       
    num //= 10            
print("Sum of digits =", total)
