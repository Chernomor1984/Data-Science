# Дан список слов. Необходимо найти самое длинное и самое короткое слово в этом списке.

strings = ["яблоко", "банан", "огурец", "виноград"]

maxWord = ""

for word in strings:
  maxWordLength = len(maxWord)
  currentLength = len(word)

  if currentLength > maxWordLength:
    maxWord = word

print(f"Самое длинное слово: {maxWord}, его длина {len(maxWord)} символа")

longest = max(strings, key=len) # Используем метод `max()` с параметром `key=len` для нахождения самой длинной строки в списке и присваиваем ее переменной `longest`
shortest = min(strings, key=len) # Используем метод `max()` с параметром `key=len` для нахождения самой длинной строки в списке и присваиваем ее переменной `longest`

print("Самая длинная строка:", longest)
print("Самая короткая строка:", shortest)