from pathlib import Path

INPUT_PATH = Path(__file__).parent / "inputs" / "input.txt"

def found_pattern(barcode: str, pattern_length: int) -> bool:
    pattern = list(barcode[0 : pattern_length])
    x_lenght_split_iterable = (barcode[i : i + pattern_length] for i in range(pattern_length, len(barcode), pattern_length))
    for current_chunk in x_lenght_split_iterable:
        for i, c in enumerate(current_chunk):
            if c != pattern[i]:
                if c == "?":
                    continue
                if pattern[i] == "?":
                    pattern[i] = c
                    continue
                return False
    return True

def get_instructions_for_barcode(barcode: str) -> int:
    #Get the minimal instructions needed for a barcode --- there is no need to know the colors
    colors = set(barcode)
    if len(colors) == 1:
        return 1
    if "?" in colors:
        colors.remove("?")
    min_instructions = len(colors)
    #Trying to build a pattern with a minimal pattern length
    for pattern_length in range(min_instructions, len(barcode)):
        if found_pattern(barcode, pattern_length):
            return pattern_length
    return len(barcode)

# main functions
def get_total_required_instructions(file_path: Path, single_line: bool = False) -> int:
    with open(file_path) as f:
        if single_line:
            return get_instructions_for_barcode("".join(f.read().splitlines()))
        total_required_instructions = 0
        for line in f:
            barcode = line.strip()
            total_required_instructions += get_instructions_for_barcode(barcode)
        return total_required_instructions

if __name__ == "__main__":
    print("Day 4 part 1 result:", get_total_required_instructions(INPUT_PATH))
    print("Day 4 part 2 result:", get_total_required_instructions(INPUT_PATH, True))
