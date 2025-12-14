"""
Создайте функцию to_list(), которая принимает неограниченное количество параметров. 
Обработайте их так, чтобы на выходе получить список из этих элементов.
"""

def funcWithVariadicParams(*params):
    paramsList = []

    for param in params:
        paramsList.append(param)
    
    return paramsList

result = funcWithVariadicParams((1,2,3,4), 5, "6", {7: "8"})
print(f"На входе {(1,2,3,4), 5, "6", {7: "8"}}, список {result}")