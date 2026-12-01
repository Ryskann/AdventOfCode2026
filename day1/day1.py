from collections import Counter
from pathlib import Path

input_path = Path(__file__).parent / "inputs" / "part1" / "input.txt"
with open(input_path) as f:
    counts = Counter(int(line.strip()) for line in f)

top_3 = counts.most_common(3)
top_3_product = top_3[0][0] * top_3[1][0] * top_3[2][0]

print("Day 1 part 1 result:", top_3_product)

bottom_3 = counts.most_common()[:-3-1:-1]
bottom_3_product = bottom_3[0][0] * bottom_3[1][0] * bottom_3[2][0]

print("Day 1 part 2 result:", bottom_3_product)