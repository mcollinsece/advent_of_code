def is_invalid_id_part1(product_id):
    """
    Part 1: Check if a product ID is invalid.
    An invalid ID is made of some sequence of digits repeated exactly twice.
    Examples: 11 (1 twice), 6464 (64 twice), 123123 (123 twice)
    """
    id_str = str(product_id)
    length = len(id_str)
    
    # Must have even length to be split into two identical halves
    if length % 2 != 0:
        return False
    
    # Split in half and check if both halves are identical
    half_length = length // 2
    first_half = id_str[:half_length]
    second_half = id_str[half_length:]
    
    return first_half == second_half


def is_invalid_id_part2(product_id):
    """
    Part 2: Check if a product ID is invalid.
    An invalid ID is made of some sequence of digits repeated at least twice.
    Examples: 12341234 (1234 two times), 123123123 (123 three times), 
              1212121212 (12 five times), 1111111 (1 seven times)
    """
    id_str = str(product_id)
    length = len(id_str)
    
    # Try all possible segment lengths (from 1 to length//2)
    # We need at least 2 segments, so segment_length can be at most length//2
    for segment_length in range(1, length // 2 + 1):
        # Check if length is divisible by segment_length
        if length % segment_length != 0:
            continue
        
        # Calculate number of segments
        num_segments = length // segment_length
        
        # Need at least 2 segments
        if num_segments < 2:
            continue
        
        # Extract the first segment
        first_segment = id_str[:segment_length]
        
        # Check if all segments are identical
        all_match = True
        for i in range(1, num_segments):
            segment_start = i * segment_length
            segment_end = segment_start + segment_length
            if id_str[segment_start:segment_end] != first_segment:
                all_match = False
                break
        
        if all_match:
            return True
    
    return False


def parse_ranges(input_line):
    """
    Parse the input line into a list of (start, end) tuples.
    Format: "start-end,start-end,..."
    """
    ranges = []
    for range_str in input_line.split(','):
        if '-' in range_str:
            start, end = map(int, range_str.split('-'))
            ranges.append((start, end))
    return ranges


def find_invalid_ids_in_range(start, end, part=1):
    """
    Find all invalid IDs in the given range [start, end] inclusive.
    part: 1 for Part 1 rules, 2 for Part 2 rules
    """
    invalid_ids = []
    for product_id in range(start, end + 1):
        if part == 1:
            is_invalid = is_invalid_id_part1(product_id)
        else:
            is_invalid = is_invalid_id_part2(product_id)
        
        if is_invalid:
            invalid_ids.append(product_id)
    return invalid_ids


def solve(part=1):
    """
    Main solution: read input, find all invalid IDs, and sum them.
    part: 1 for Part 1 rules, 2 for Part 2 rules
    """
    # Read the input file
    with open('./input.txt', 'r') as f:
        input_line = f.read().strip()
    
    # Parse ranges
    ranges = parse_ranges(input_line)
    
    # Find all invalid IDs across all ranges
    all_invalid_ids = []
    for start, end in ranges:
        invalid_ids = find_invalid_ids_in_range(start, end, part)
        all_invalid_ids.extend(invalid_ids)
    
    # Sum all invalid IDs
    total = sum(all_invalid_ids)
    
    return total


# Test with the example from the README
def test_example_part1():
    """
    Test Part 1 with the example ranges from the README.
    Expected result: 1227775554
    """
    test_ranges = [
        (11, 22),
        (95, 115),
        (998, 1012),
        (1188511880, 1188511890),
        (222220, 222224),
        (1698522, 1698528),
        (446443, 446449),
        (38593856, 38593862),
        (565653, 565659),
        (824824821, 824824827),
        (2121212118, 2121212124)
    ]
    
    all_invalid = []
    for start, end in test_ranges:
        invalid_ids = find_invalid_ids_in_range(start, end, part=1)
        all_invalid.extend(invalid_ids)
        print(f"Range {start}-{end}: {invalid_ids}")
    
    total = sum(all_invalid)
    print(f"\nPart 1 - Total invalid IDs (expected 1227775554): {total}")
    return total == 1227775554


def test_example_part2():
    """
    Test Part 2 with the example ranges from the README.
    Expected result: 4174379265
    """
    test_ranges = [
        (11, 22),
        (95, 115),
        (998, 1012),
        (1188511880, 1188511890),
        (222220, 222224),
        (1698522, 1698528),
        (446443, 446449),
        (38593856, 38593862),
        (565653, 565659),
        (824824821, 824824827),
        (2121212118, 2121212124)
    ]
    
    all_invalid = []
    for start, end in test_ranges:
        invalid_ids = find_invalid_ids_in_range(start, end, part=2)
        all_invalid.extend(invalid_ids)
        print(f"Range {start}-{end}: {invalid_ids}")
    
    total = sum(all_invalid)
    print(f"\nPart 2 - Total invalid IDs (expected 4174379265): {total}")
    return total == 4174379265


if __name__ == "__main__":
    # Run Part 1 test
    print("=" * 60)
    print("PART 1 - Testing with example ranges...")
    print("=" * 60)
    test_part1_passed = test_example_part1()
    print(f"Part 1 test passed: {test_part1_passed}\n")
    
    # Solve Part 1
    result_part1 = solve(part=1)
    print(f"Part 1 - Sum of all invalid IDs: {result_part1}\n")
    
    # Run Part 2 test
    print("=" * 60)
    print("PART 2 - Testing with example ranges...")
    print("=" * 60)
    test_part2_passed = test_example_part2()
    print(f"Part 2 test passed: {test_part2_passed}\n")
    
    # Solve Part 2
    result_part2 = solve(part=2)
    print(f"Part 2 - Sum of all invalid IDs: {result_part2}")

