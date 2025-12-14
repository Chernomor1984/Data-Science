list = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

if list != []:
    first = list[0]
    last = list[-1]
    print(f"new list: {[first, last]}")
else:
    print("list is empty")

num = 123
text = '123'
print(type(num), type(text), sep='\n')