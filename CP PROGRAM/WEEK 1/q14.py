a = int(input("Enter A: "))
b = int(input("Enter B: "))
c = int(input("Enter C: "))

if a <= b and a <= c:
    print("Min =", a)
elif b <= a and b <= c:
    print("Min =", b)
else:
    print("Min =", c)
