import sys

def merge(arr, left, mid, right):
    
    # 1. Создаю копии левой и правой частей
    # Левая часть: от left до mid-1
    L = arr[left:mid]
    # Правая часть: от mid до right-1
    R = arr[mid:right]
    
    i = 0  # Указатель для левой части
    j = 0  # Указатель для правой части
    k = left  # Указатель для записи в исходный массив
    
    # 2. Сливаю элементы по порядку
    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1
        
    # 3. Дописываю оставшиеся элементы (если есть)
    # Остаться могут только в одном из списков, так как второй уже пуст
    while i < len(L):
        arr[k] = L[i]
        i += 1
        k += 1
        
    while j < len(R):
        arr[k] = R[j]
        j += 1
        k += 1

def merge_sort(arr, left, right):
    
    # Базовый случай: если длина подмассива <= 1, он уже отсортирован
    if right - left <= 1:
        return
        
    # Нахожу середину полуинтервала
    mid = (left + right) // 2
    
    # Рекурсивно сортирую левую половину [left, mid)
    merge_sort(arr, left, mid)
    
    # Рекурсивно сортирую правую половину [mid, right)
    merge_sort(arr, mid, right)
    
    # Сливаю две отсортированные половины
    merge(arr, left, mid, right)

def solve():
    # Читаю весь ввод сразу для скорости
    data = sys.stdin.read().split()
    if not data:
        return
        
    n = int(data[0])
    arr = list(map(int, data[1:n+1]))
    
    # Запускаю сортировку на всем массиве [0, n)
    merge_sort(arr, 0, n)
    
    # Вывожу результат
    print(" ".join(map(str, arr)))

if __name__ == '__main__':
    solve()