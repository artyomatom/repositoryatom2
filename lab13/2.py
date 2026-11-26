import sys

def solve():

    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    intervals = []
    

    idx = 1
    for _ in range(n):
        start = int(data[idx])
        end = int(data[idx + 1])
        intervals.append((start, end))
        idx += 2
        

    intervals.sort()
    
    result = []

    current_start, current_end = intervals[0]
    

    for i in range(1, n):
        start, end = intervals[i]
        
        if start <= current_end:

            current_end = max(current_end, end)
        else:

            result.append((current_start, current_end))
            current_start = start
            current_end = end
            

    result.append((current_start, current_end))
    

    out = []
    for start, end in result:
        out.append(f"{start} {end}")
    print("\n".join(out))

if __name__ == '__main__':
    solve()