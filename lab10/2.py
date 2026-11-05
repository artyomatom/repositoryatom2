from itertools import product

phone = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
         '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}

digits = input().strip()
combos = [''.join(c) for c in product(*[phone[d] for d in digits])]
print(" ".join(combos))