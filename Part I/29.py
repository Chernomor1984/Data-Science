"""
Создайте список month месяцев года.
Создайте список season времен года.
Выведите списки на экран.
Используя созданные списки month и season, создайте словарь year, где ключи словаря - времена года, а значения ключей - списки месяцев для каждого времени.
Обращением к ключу созданного словаря выведите все месяцы лета.
"""
months = ["dec", "jan", "feb", "march", "april", "may", "june", "july", "aug", "sep", "oct", "nov"]
seasons = ["winter", "spring", "summer", "autumn"]
year = {}

for index in range(0, len(seasons)):
    season = seasons[index]
    step = 3
    startIndex = index * step
    endIndex = startIndex + step
    year[season] = months[startIndex : endIndex]

print(f"year: {year}")