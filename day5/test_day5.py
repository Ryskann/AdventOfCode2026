from pathlib import Path
import sys

from day5 import code_day5

test_file_path = Path(__file__).parent / "inputs" / "test_input.txt"

def test_operation_creation_adn_execution():
    operations = code_day5.get_operations(test_file_path)
    assert operations[0](0) == 9
    assert operations[1](9) == 81
    assert operations[2](81) == 40
    assert operations[3](40) == 40
    assert operations[4](40) == 50
    assert operations[5](50) == 5

def test_sum_of_possible_sequence():
    operations = code_day5.get_operations(test_file_path)
    all_sequences = code_day5.get_all_sequences_for_length(operations, 3)
    possible_results = code_day5.get_all_possible_results_from_sequences(all_sequences)
    assert sum(possible_results) == 4268

def test_sum_of_all_results_fitting_on_screen():
    sys.setrecursionlimit(10000)
    operations = code_day5.get_operations(test_file_path)
    all_possible_results_fitting_on_screen = code_day5.get_all_possible_results_fitting_on_screen(operations, 4)
    assert sum(all_possible_results_fitting_on_screen) == 35332647