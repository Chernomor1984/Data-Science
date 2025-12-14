# Напишите программу, которая удаляет все элементы из списка, удовлетворяющие определенному условию (например, все элементы больше числа 3).

my_list = [1, 2, 3, 4, 5, 6]
my_list2 = my_list.copy()

for num in my_list2:
  if num <= 3:
    my_list.remove(num)

print(f"final list: {my_list}")