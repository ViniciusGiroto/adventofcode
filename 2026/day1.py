from collections import Counter
from math import prod

with open("day1.in.txt", "r") as f:
    ids = map(int, f.readlines())

counts = Counter(ids).most_common()

# part 1
print("Most common product: ", prod(pair[0] for pair in counts[:3]))

# part 2
print("Least common product: ", prod(pair[0] for pair in counts[-3:]))
