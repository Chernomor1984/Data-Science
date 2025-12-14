"""
Возьмите список list_1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]. 
В цикле создайте новый список, используя текущий, но только из четных значений, где значения стоят в обратном порядке от большего к меньшему.
"""
list_1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evenList = []

for num in list_1:
  if num % 2 == 0:
    evenList.append(num)

evenList.sort(reverse=True)
print(f"{evenList}")

evenList = [num for num in range(len(list_1), 1, -2)]
print(f"{evenList}")