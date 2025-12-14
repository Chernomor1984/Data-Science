"""
Создайте словарь (dict) c ключами, соответствующими числам от 1 до 10 включительно и значениями, соответствующими квадратам ключей.
"""
keys = [value for value in range(1, 11)]
valueGenerator = (value**2 for value in range(1, 11))
values = list(valueGenerator)
valuesDict = dict(zip(keys, values))
print(valuesDict)