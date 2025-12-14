# Напишите программу, которая будет находить самое длинное слово в заданной строке.

import re
string = "Привет, как дела?"
array = re.findall(r"\w+", string)
print(array)
longestWord = array[0] if len(array) > 0 else ""

for word in array:
    if len(word) > len(longestWord):
        longestWord = word

print(f"longest word is {longestWord}")
