# лабораторная работа 10
![](screen\image.png)

## 1 идея: реализация через backtrack

1. import sys - быстрое чтение
2. digits = sys.stdin.readline().strip() - чтение одной строки и перенос с strip()
3. далее делаем словарь phone. не список, тк по строке тоже можем итероваться
4. result[] - пустой список
### рекурсивная функция backtrack

1. ввод функции зависящей от index (номер обрабатываемой цифры) current (строка которую мы собрали из предыдущих)
2. случай рекурсии
```
if index == len(digits)
	result.append(current)
	return
```

если мы собрали все цифры выход из функции

3. for ch in phone[digits[index]]:
берем цифру смотрим, что ей соответствует и идем циклом по буквам

4. рекурсивный вызов
```
backtrack(index + 1, current + ch)
```

к текущей строке current приклеиваем ch и переходим к след. цифре index + 1

5. запуск и вывод

backtrack(0, '') - обрабатываем с индексом 0, текущая строка пустая

6. print(''.join(result))
7.  if __name__ = '__main__':
8. solve()

6 7 8 - склеили комбинации, и запуск solve, если файл открыт напрямую.


дерево вызова:

```
backtrack(0, "")
├─ ch='a' → backtrack(1, "a")
│           ├─ ch='d' → backtrack(2, "ad") → result=["ad"]
│           ├─ ch='e' → backtrack(2, "ae") → result=["ad","ae"]
│           └─ ch='f' → backtrack(2, "af") → result=["ad","ae","af"]
├─ ch='b' → backtrack(1, "b")
│           ├─ ch='d' → result=[...,"bd"]
│           ├─ ch='e' → result=[...,"be"]
│           └─ ch='f' → result=[...,"bf"]
└─ ch='c' → backtrack(1, "c")
            ├─ ch='d' → result=[...,"cd"]
            ├─ ch='e' → result=[...,"ce"]
            └─ ch='f' → result=[...,"cf"]
```


## решение через итертулс для декартового произведения


