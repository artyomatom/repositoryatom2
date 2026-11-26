import sys
data = sys.stdin.read().split()
n = int(data[0])
intervals = []
for i in range(1, 2 * n, 2):
    intervals.append((int(data[i]), int(data[i+1])))
sort = sorted(intervals, key = lambda x: (x[0], x[1]))
print(sort)
