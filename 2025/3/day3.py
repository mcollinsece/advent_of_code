def find_max_joltage_part1(bank):
    """
    Part 1: Find the maximum joltage possible from a bank of batteries.
    We need to select exactly 2 batteries (in order) to form a two-digit number.
    
    Args:
        bank: String of digits representing battery joltages
        
    Returns:
        Maximum two-digit number that can be formed
    """
    max_joltage = 0
    
    # Try all pairs of batteries (i < j to maintain order)
    for i in range(len(bank)):
        for j in range(i + 1, len(bank)):
            # Form two-digit number: first digit * 10 + second digit
            joltage = int(bank[i]) * 10 + int(bank[j])
            max_joltage = max(max_joltage, joltage)
    
    return max_joltage


def find_max_joltage_part2(bank):
    """
    Part 2: Find the maximum joltage possible from a bank of batteries.
    We need to select exactly 12 batteries (in order) to form a 12-digit number.
    
    This is equivalent to removing (len(bank) - 12) digits while maintaining order
    to maximize the remaining number.
    
    Uses a greedy stack approach: keep larger digits as early as possible.
    
    Args:
        bank: String of digits representing battery joltages
        
    Returns:
        Maximum 12-digit number that can be formed (as integer)
    """
    target_length = 12
    
    # If bank is shorter than target, we can't form the number
    if len(bank) < target_length:
        return 0
    
    # If bank is exactly target length, return it as-is
    if len(bank) == target_length:
        return int(bank)
    
    # We need to remove (len(bank) - target_length) digits
    # Use greedy approach: keep larger digits earlier
    digits_to_remove = len(bank) - target_length
    stack = []
    
    for digit in bank:
        # While we can still remove digits and current digit is larger than last kept digit,
        # remove the smaller digit (to keep larger digits earlier)
        while digits_to_remove > 0 and stack and stack[-1] < digit:
            stack.pop()
            digits_to_remove -= 1
        stack.append(digit)
    
    # If we still need to remove more digits, remove from the end
    # (these are the smallest remaining digits)
    while digits_to_remove > 0:
        stack.pop()
        digits_to_remove -= 1
    
    # Convert stack to number
    result = ''.join(stack)
    return int(result)


def solve(part=1):
    """
    Main solution: read input, find max joltage for each bank, and sum them.
    
    Args:
        part: 1 for Part 1 (2 batteries), 2 for Part 2 (12 batteries)
    """
    total_joltage = 0
    
    # Read the input file
    with open('./input.txt', 'r') as f:
        banks = [line.strip() for line in f if line.strip()]
    
    # Find max joltage for each bank
    for bank in banks:
        if part == 1:
            max_jolt = find_max_joltage_part1(bank)
        else:
            max_jolt = find_max_joltage_part2(bank)
        total_joltage += max_jolt
    
    return total_joltage


def test_example_part1():
    """
    Test Part 1 with the example from the README.
    Expected total: 357
    """
    test_banks = [
        "987654321111111",
        "811111111111119",
        "234234234234278",
        "818181911112111"
    ]
    
    expected_results = [98, 89, 78, 92]
    total = 0
    
    print("Testing Part 1 example banks:")
    for i, bank in enumerate(test_banks):
        max_jolt = find_max_joltage_part1(bank)
        total += max_jolt
        expected = expected_results[i]
        match = "✓" if max_jolt == expected else "✗"
        print(f"  {bank[:20]}... -> {max_jolt} (expected {expected}) {match}")
    
    print(f"\nPart 1 - Total joltage: {total} (expected 357)")
    return total == 357


def test_example_part2():
    """
    Test Part 2 with the example from the README.
    Expected results:
    - 987654321111111 -> 987654321111
    - 811111111111119 -> 811111111119
    - 234234234234278 -> 434234234278
    - 818181911112111 -> 888911112111
    Expected total: 3121910778619
    """
    test_banks = [
        "987654321111111",
        "811111111111119",
        "234234234234278",
        "818181911112111"
    ]
    
    expected_results = [987654321111, 811111111119, 434234234278, 888911112111]
    total = 0
    
    print("Testing Part 2 example banks:")
    for i, bank in enumerate(test_banks):
        max_jolt = find_max_joltage_part2(bank)
        total += max_jolt
        expected = expected_results[i]
        match = "✓" if max_jolt == expected else "✗"
        print(f"  {bank[:20]}... -> {max_jolt} (expected {expected}) {match}")
    
    print(f"\nPart 2 - Total joltage: {total} (expected 3121910778619)")
    return total == 3121910778619


if __name__ == "__main__":
    # Run Part 1 test
    print("=" * 60)
    print("PART 1 - Testing with example banks...")
    print("=" * 60)
    test_part1_passed = test_example_part1()
    print(f"Part 1 test passed: {test_part1_passed}\n")
    
    # Solve Part 1
    result_part1 = solve(part=1)
    print(f"Part 1 - Total output joltage: {result_part1}\n")
    
    # Run Part 2 test
    print("=" * 60)
    print("PART 2 - Testing with example banks...")
    print("=" * 60)
    test_part2_passed = test_example_part2()
    print(f"Part 2 test passed: {test_part2_passed}\n")
    
    # Solve Part 2
    result_part2 = solve(part=2)
    print(f"Part 2 - Total output joltage: {result_part2}")

