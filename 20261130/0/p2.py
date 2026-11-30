with open('o', 'w+') as file:
    print('Hello, world\n Ans\n', file=file)

with open('o', 'rb') as file:
    print(sorted(file.readlines()))

with open('o', 'r+') as file:
    print('Hello, world\n Ans\n', file=file)
    print(*sorted(file.readlines()), file=file)
