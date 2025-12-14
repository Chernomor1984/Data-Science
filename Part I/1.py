"""
Страницы в книге пронумерованы последовательно, начиная с 1. Всего сумма кол-ва символов в числах страниц - 1578. Сколько страниц в книге?

Пример:

В книге 12 страниц, из них 9 страниц с одним знаком (1,2...,9) и три с двумя знаками (10, 11, 12). Расчет количества знаков: 1х9 + 3х2 = 15.
"""

# Так как в номерах страниц 1578 знаков, то можно сделать вывод, что в книге трёхзначное число страниц.
# Всего 9 страниц с одним знаком, 90 страниц с двумя знаками и n страниц с тремя знаками.
# Нахождение n: 1*9 + 2*90 + n*3 = 1578
oneDigitPages = 9
twoDigitPages = 10 * 9
threeDigitPages = (1578 - oneDigitPages - twoDigitPages) / 3
print(f"threeDigitPages: {int(threeDigitPages)}")
totalNumberOfPages = threeDigitPages + oneDigitPages + twoDigitPages
print(f"totalNumberOfPages: {int(totalNumberOfPages)}")