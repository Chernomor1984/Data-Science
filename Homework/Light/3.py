"""
Вы уже знаете, что кортежи являются неизменяемыми, но как быть, если нам нужно удалить элемент кортежа? 
Создайте функцию del_from_tuple(tpl, elem), которая будет удалять первое появление 
определенного элемента (elem) из кортежа (tpl) и возвращать кортеж без него.
Если в кортеже (tpl) нет указанного элемента (elem), то функция должна вернуть кортеж в исходном виде.
"""

def del_from_tuple(tupleObject, item):
    if item not in tupleObject:
        return tupleObject
    else:
        array = list(tupleObject)
        array.remove(item)
        return tuple(array)

tuple1 = (1, 2, 3, 4)
item = 2
result = del_from_tuple(tuple1, item)
print(f"Tuple: {tuple1}, item: {item}, result: {result}")

tuple2 = (1, 2, 3, 4, 3, 3, 3, 3)
item = 3
result = del_from_tuple(tuple2, item)
print(f"Tuple: {tuple2}, item: {item}, result: {result}")

item = 6
result = del_from_tuple(tuple1, item)
print(f"Tuple: {tuple1}, item: {item}, result: {result}")
