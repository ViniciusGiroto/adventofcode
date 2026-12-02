from collections.abc import Iterable

PATTERN = "roygbv"
PRIORITY_PATTERN = PATTERN[1:] + PATTERN[:1]


def calc_distance(instructions: Iterable[str]) -> int:
    total = 0
    curr = 0

    for c in instructions:
        # assumes index can never be -1
        index = PATTERN.find(c)
        total += index - curr

        if index <= curr:
            total += len(PATTERN)

        curr = index

    return total


def optimize_distance(instructions: Iterable[str]) -> list[str]:
    return sorted(instructions, key=lambda it: PRIORITY_PATTERN.index(it), reverse=True)


# part 1
instructions = input().strip()
print(f"Walked distance: {calc_distance(instructions)}")

# part 2
optimal_instructions = optimize_distance(instructions)
print(f"Optimized distance: {calc_distance(optimal_instructions)}")
