def solve_dial_puzzle_part1(rotations):
    """
    Part 1: Count how many times the dial lands on 0 after a rotation.
    """
    position = 50
    zero_count = 0
    
    for rotation in rotations:
        direction = rotation[0]
        amount = int(rotation[1:])
        
        if direction == 'L':
            # Rotate left (decrease position)
            position = (position - amount) % 100
        else:  # direction == 'R'
            # Rotate right (increase position)
            position = (position + amount) % 100
        
        # Check if we landed on 0
        if position == 0:
            zero_count += 1
    
    return zero_count

def solve_dial_puzzle_part2(rotations):
    """
    Part 2: Count every time the dial points at 0, including during rotations.
    """
    position = 50
    zero_count = 0
    
    for rotation in rotations:
        direction = rotation[0]
        amount = int(rotation[1:])
        
        # For each click during the rotation, check if we pass through 0
        for click in range(amount):
            if direction == 'L':
                # Rotate left one click
                position = (position - 1) % 100
            else:  # direction == 'R'
                # Rotate right one click
                position = (position + 1) % 100
            
            # Check if we're at 0
            if position == 0:
                zero_count += 1
    
    return zero_count

# Read the input file
with open('./input.txt', 'r') as f:
    rotations = [line.strip() for line in f if line.strip()]

# Solve Part 1
result_part1 = solve_dial_puzzle_part1(rotations)
print(f"Part 1 - The password is: {result_part1}")

# Solve Part 2
result_part2 = solve_dial_puzzle_part2(rotations)
print(f"Part 2 - The password is: {result_part2}")

# Test with the example
test_rotations = [
    "L68", "L30", "R48", "L5", "R60",
    "L55", "L1", "L99", "R14", "L82"
]
test_result_part1 = solve_dial_puzzle_part1(test_rotations)
test_result_part2 = solve_dial_puzzle_part2(test_rotations)
print(f"\nTest Part 1 (should be 3): {test_result_part1}")
print(f"Test Part 2 (should be 6): {test_result_part2}")

