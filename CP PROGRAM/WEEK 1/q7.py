a = int(input("Angle 1: "))
b = int(input("Angle 2: "))
c = int(input("Angle 3: "))

if a + b + c == 180:
    if a == 90 or b == 90 or c == 90:
        print("Right triangle")
    elif a > 90 or b > 90 or c > 90:
        print("Obtuse triangle")
    else:
        print("Acute triangle")
else:
    print("Not a valid triangle")
