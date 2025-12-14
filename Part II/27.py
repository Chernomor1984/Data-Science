# Напишите программу, которая принимает отсортированный список чисел и новое число, и вставляет его в правильную позицию в списке.
numbers = [1, 3, 5, 7, 9, 11, 14, 15, 17, 19, 22, 26, 28, 30, 33]
new_number = 16
lowerBound = 0
upperBound = len(numbers)

while upperBound != lowerBound:
  middle = lowerBound + (upperBound - lowerBound) // 2
  print(f"middle = {middle}")

  if numbers[middle] > new_number:
    upperBound = middle
    print(f"upperBound = {upperBound}")
  elif numbers[middle] < new_number:
    lowerBound = middle + 1
    print(f"lowerBound = {lowerBound}")
  else:
    break

print(f"старый массив: {numbers}")
numbers.insert(lowerBound, new_number)
print(f"новый массив: {numbers}")