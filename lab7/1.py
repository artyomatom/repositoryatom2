def generate_psp(n: int):
    if n == 0:
        print("")
        return
    
    result = []
    
    def backtrack(current: str, open_count: int, close_count: int):
        # если длина достигла 2n — последовательность готова
        if len(current) == 2 * n:
            result.append(current)
            return
        
        # пробую ( — это даёт лексикографический порядок
        if open_count < n:
            backtrack(current + '(', open_count + 1, close_count)
        
        # пробую ) — если это не нарушит правильность
        if close_count < open_count:
            backtrack(current + ')', open_count, close_count + 1)
    
    backtrack("", 0, 0)
    
    for seq in result:
        print(seq)

if __name__ == '__main__':
    n = int(input())
    generate_psp(n)