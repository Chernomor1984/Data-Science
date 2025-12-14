"""
Дана текстовая фраза:
phrase = "В чащах юга жил бы цитрус? Да, но фальшивый экземпляр!"
Ваша задача: посчитать и вывевести на экран количество символов (с учетом пробелов и знаков препинания) до буквы е.
"""
phrase = "В чащах юга жил бы цитрус? Да, но фальшивый экземпляр!"
symbolToFind = "е"
#№1
letterCount = 0

for symbol in phrase:
  if symbol.lower() == symbolToFind:
    break
  else:
    letterCount += 1

if letterCount < len(phrase):
  print(f"Количество символов во фразе '{phrase}' до буквы '{symbolToFind}' равно {letterCount}")
else:
  print(f"В строке '{phrase}' нет буквы '{symbolToFind}'")

#№2
foundSymbol = False

for (index, symbol) in enumerate(phrase):
  if symbol.lower() == symbolToFind:
    foundSymbol = True
    break

if foundSymbol:
  print(f"Количество символов во фразе '{phrase}' до буквы '{symbolToFind}' равно {index}")
else:
  print(f"В строке '{phrase}' нет буквы '{symbolToFind}'")
  
  
#№3
index = phrase.find(symbolToFind)

if index == -1:
  print(f"В строке '{phrase}' нет буквы '{symbolToFind}'")
else:
  print(f"Количество символов во фразе '{phrase}' до буквы '{symbolToFind}' равно {index}")

#№4
try:
  index = phrase.index(symbolToFind)
  print(f"Количество символов во фразе '{phrase}' до буквы '{symbolToFind}' равно {index}")
except ValueError:
  print(f"В строке '{phrase}' нет буквы '{symbolToFind}'")