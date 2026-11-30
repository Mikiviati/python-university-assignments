with open('o', 'br+') as file:
    size = file.seek(0, 2)
    file.seek(0, 0)
    first_part = file.read(size//2)
    second_part = file.read(size//2)
    file.seek(0, 0)
    file.write(second_part)
    file.write(first_part)
