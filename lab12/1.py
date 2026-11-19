import sys
from collections import Counter

def solve():
    data = sys.stdin.read().split()

    # извлеку данные по индексам

    n = int(data[0])
    id = [int(x) for x in data[1:n + 1]]
    k = int(data[n+1])

    # считаем колво студентво каждого вуза

    count = Counter(id)

    # сортируем список пар

    sort = sorted(counts.items(), key = lambda x: (-x[1], x[0]))
    result = [str(x[0] for x in sort[:k])]

    print("".join(result))
if __name__ == '__main__':
    solve()
