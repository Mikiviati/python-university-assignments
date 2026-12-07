def interpret_assembly(instruction_str):
    parts = instruction_str.split()
    match parts:
        case ["mov", r1, r2]:
            print(f"moving {r2} to {r1}")
        
        case [cmd, *reglist] if cmd in ("push", "pop"):
            print(f"{cmd}ing {' '.join(reglist)}")

        case [cmd, r1]:
            print(f"making {cmd} with {r1}")

        case _:
            print("Parse error")

interpret_assembly("mov ax bx")
interpret_assembly("push esr1 esr2 esr112")
interpret_assembly("pop dx")
interpret_assembly("add cx")
interpret_assembly("mov ax")
interpret_assembly("invalid command format")
interpret_assembly("mov ax bx cx")
interpret_assembly("nop")
