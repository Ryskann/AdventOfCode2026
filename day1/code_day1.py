from collections import Counter
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "inputs" / "input.txt"

def get_counts(file_path: Path) -> Counter[int]:
    with open(file_path) as f:
        return Counter(int(line.strip()) for line in f)

def get_top_3_product(counts: Counter[int]) -> int:
    top_3 = counts.most_common(3)
    return top_3[0][0] * top_3[1][0] * top_3[2][0]

def get_bottom_3_product(counts: Counter[int]) -> int:
    bottom_3 = counts.most_common()[:-3-1:-1]
    return bottom_3[0][0] * bottom_3[1][0] * bottom_3[2][0]


if __name__ == "__main__":
    counts = get_counts(INPUT_PATH)
    top_3_product = get_top_3_product(counts)
    print("Day 1 part 1 result:", top_3_product)

    bottom_3_product = get_bottom_3_product(counts)
    print("Day 1 part 2 result:", bottom_3_product)