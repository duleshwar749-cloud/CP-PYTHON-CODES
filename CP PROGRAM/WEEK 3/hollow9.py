# hollow pattern
n = 5
for i in range(n, 0 , -1):
    left = "*" * i
    gap = " " * (2*(n-i))
    right = "*" * i 
    print(left +gap + right)