import sys

def solve(data: str):
    # Keep only parentheses
    instructions = [c for c in data if c in "()"]

    # ---- Part 1: Final Floor ----
    floor = 0
    for c in instructions:
        if c == "(":
            floor += 1
        else:
            floor -= 1

    # ---- Part 2: First Basement Entry (floor goes to -1) ----
    current_floor = 0
    position = None  # 1-based index

    for idx, c in enumerate(instructions, start=1):
        if c == "(":
            current_floor += 1
        else:
            current_floor -= 1

        if current_floor == -1:
            position = idx
            break

    return floor, position


def main():
    if len(sys.argv) < 2:
        print("Usage: python solution.py <inputfile>")
        return

    filename = sys.argv[1]
    with open(filename, "r") as f:
        data = f.read()

    floor, basement_pos = solve(data)

    print(f"Part 1: Final Floor = {floor}")
    print(f"Part 2: First Basement Entry at Position = {basement_pos}")


if __name__ == "__main__":
    main()
