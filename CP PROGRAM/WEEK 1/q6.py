x = int(input("Enter 1st: "))
y = int(input("Enter 2nd: "))
z = int(input("Enter 3rd: "))

if x >= y and x >= z:
    print("Max =", x)
elif y >= x and y >= z:
    print("Max =", y)
else:
    print("Max =", z)
