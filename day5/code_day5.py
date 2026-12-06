from pathlib import Path
from collections.abc import Callable, Iterator
from itertools import product
import sys

INPUT_PATH = Path(__file__).parent / "inputs" / "input.txt"

def get_operation(instruction: str) -> Callable[[int], int]:
    def append_operation_costructor(instruction: str) -> Callable[[int], int]:
        add = int(instruction)
        def append_operation(current: int) -> int:
            return current * 10 + add
        return append_operation

    def multiply_operation_constructor(instruction: str) -> Callable[[int], int]:
        multiplier = int(instruction[1:])
        def multyply_operation(current: int) -> int:
            return current * multiplier
        return multyply_operation

    def divide_operation_constructor(instruction: str) -> Callable[[int], int]:
        divider = int(instruction[1:])
        def divide_operation(current: int) -> int:
            return int(current / divider)
        return divide_operation

    def replace_operation_constructor(instruction: str) -> Callable[[int], int]:
        old, new = instruction.split("->")
        def replace_operation(current: int) -> int:
            return int(str(current).replace(str(old), str(new)))
        return replace_operation

    def oct_operation(current: int) -> int:
        return int(f"{current:o}")

    def bksp_operation(current: int) -> int:
        return int(current / 10)
    
    if "->" in instruction:
        return replace_operation_constructor(instruction)
    match instruction[0]:
        case "*":
            return multiply_operation_constructor(instruction)
        case "/":
            return divide_operation_constructor(instruction)
        case "o":
            return oct_operation
        case "b":
            return bksp_operation
        case _:
            return append_operation_costructor(instruction)

def get_operations(file_path: Path):
    operations: list[Callable[[int], int]] = []
    with open(file_path) as f:
        for operation in f.readline().split(" "):
            operations.append(get_operation(operation.strip("[]")))
    return operations

def get_all_sequences_for_length(operations: list[Callable[[int], int]], limit: int) -> Iterator[tuple[Callable[[int], int], ...]]:
    return (
        combo
        for length in range(1, limit + 1)
        for combo in product(operations, repeat=length)
    )

def get_sequence_result(sequence: tuple[Callable[[int], int], ...]) -> int:
    result = 0
    for operation in sequence:
        result = operation(result)
    return result

def get_all_possible_results_from_sequences(sequences: Iterator[tuple[Callable[[int], int], ...]]) -> set[int]:
    possible_results = set([0])
    for sequence in sequences:
        possible_results.add(get_sequence_result(sequence))
    return possible_results

def looking_for_all_possible_results_fitting_on_screen(
        operations : list[Callable[[int], int]],
        screen_limit: int,
        result_set: set[int],
        current_result: int,
        first_loop: bool = False
        ):
    if current_result <= 0 and not first_loop:
        return
    for operation in operations:
        new_result = operation(current_result)
        if new_result >= 10 ** screen_limit: # result does not fit screen_size 
            continue
        if new_result in result_set: # result already explored
            continue
        result_set.add(new_result)
        looking_for_all_possible_results_fitting_on_screen(operations, screen_limit, result_set, new_result)

def get_all_possible_results_fitting_on_screen(operations:  list[Callable[[int], int]], screen_limit: int) -> set[int]:
    result_set = set([0])
    looking_for_all_possible_results_fitting_on_screen(operations, screen_limit, result_set, 0, True)
    return result_set

if __name__ == "__main__":
    sys.setrecursionlimit(10000)

    operations = get_operations(INPUT_PATH)
    all_sequences = get_all_sequences_for_length(operations, 3)
    possible_results = get_all_possible_results_from_sequences(all_sequences)
    print("Day 5 part 1 result:", sum(possible_results))

    all_possible_results_fitting_on_screen = get_all_possible_results_fitting_on_screen(operations, 4)
    print("Day 5 part 2 result:", sum(all_possible_results_fitting_on_screen))
