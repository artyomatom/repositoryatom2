import sys

data = sys.stdin.read().split()
n = int(data[0])
a = list(map(int, data[1:n+1]))



for i in range(n-1):
    swapped = False
    for j in range(0, n-1-i):
        if a[j] > a[j+1]:
            a[j], a[j+1] = a[j+1], a[j]
            swapped = True
    if not swapped:
        break
print(*a)
