initial_str = input()
parts = initial_str.split()

first, second, third = parts
print(first, second, third)

while True:
    test_str = input()
    if not test_str:
        break
    
    words = test_str.split()

    match words:
        case [first, *rest] if "yes" in words:
            print(f"1:'{first}'")

        case [second]:
            print(f"2:'{second}'")

        case [third, *middle_parts, second]:
            print(f"3:'{third}', '{second}'")
