import sys

def solve():
    digits = sys.stdin.readline().strip()

    phone = {
        '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl', 
        '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
    }

    result = []

    def backtrack(index, current):
        if index == len(digits):
            result.append(current)
            return
        for ch in phone[digits[index]]:
            backtrack(index + 1, current + ch)
    backtrack(0, '')
    print(''.join(result))

if __name__ == '__main__':
    solve()
