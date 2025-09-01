#hollow V shape
n = 5
for i in range(1,n+1):
    left = "*" * i
    gap = " " * (2*(n-i))
    right = "*" * i
    print(left+gap+right)