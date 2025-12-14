# Напишите программу, которая будет проверять, является ли заданная строка палиндромом.
originalString = "А роза упала на лапу Азора"
string = originalString.lower().replace(" ", "")
print(f"исходная обработанная строка: {string}")
reverted = string[::-1]
print(f"перевёрнутая строка: {reverted}")

if string == reverted:
  print(f"{originalString} является палиндромом")
else:
  print(f"{originalString} НЕ является палиндромом")