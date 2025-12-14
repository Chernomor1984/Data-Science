"""
Напишите программу, которая запрашивает у пользователя число n - количество строк, и выводит треугольник Паскаля до n-ой строки.
Треугольник Паскаля - это треугольник чисел, в котором каждое число равно сумме двух чисел, расположенных над ним. 
Первая строка треугольника состоит из числа 1, каждая следующая строка получается путем сложения двух чисел из предыдущей строки и добавления единицы в начало и конец строки.
Пример: Введите количество строк: 5
     1
    1 1
   1 2 1
  1 3 3 1
 1 4 6 4 1
 Подсказка: Для вычисления чисел треугольника Паскаля можно использовать формулу сочетаний.
"""
import math

def calcCoef(k: int, n: int):
    nFactorial = math.factorial(n)
    kFactorial = math.factorial(k)
    diffFactorial = math.factorial(n - k)

    return (int(nFactorial / (kFactorial * diffFactorial)))

numberOfRows = int(input("Введите число строк треугольника Паскаля: "))

for index in range(numberOfRows):
    print(" " * (numberOfRows - index), end="")
    numberOfDigitsInRow = index + 1
    repeatedList = [index] * numberOfDigitsInRow
    digits = [i for i in range(numberOfDigitsInRow)]
    result = list(map(calcCoef, digits, repeatedList))
    print(" ".join(map(str, result)))
