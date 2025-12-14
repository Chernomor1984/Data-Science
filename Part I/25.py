#from math import sqrt
import math
"""
Напишите код, который находит расстояние между двумя точками на плоскости по координатам этих точек. 
Найдите расстояние между точками с координатами (2,4) и (7,11) и округлите ответ до десятых.
"""
point1 = (2, 4)
point2 = (7, 11)
x1, y1 = point1
x2, y2 = point2
distance = math.sqrt((x1 - x2)**2 + (y1 - y2)**2)
print(f"distance between point {point1} and point {point2} is {round(distance, 1)}")