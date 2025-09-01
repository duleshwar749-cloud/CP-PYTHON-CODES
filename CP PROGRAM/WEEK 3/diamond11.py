n = 5
# top half
for i in range(n, 0, -1):
    left = "*" * i
    gap = " " * (2*(n-i))
    right= "*" * i
    print(left + gap + right)
# bottom half
for i in range(1, n+1):
        left = "*" * i
        gap = " " * (2*(n-i))
        right = "*" * i
        print(left + gap + right)
    