from pathlib import Path

from day1 import code_day1

test_file_path = Path(__file__).parent / "inputs" / "test_input.txt"

def test_get_top_3_product():
    counts = code_day1.get_counts(test_file_path)
    result = code_day1.get_top_3_product(counts)
    assert result == 186276 

def test_get_bottom_3_product():
    counts = code_day1.get_counts(test_file_path)
    result = code_day1.get_bottom_3_product(counts)
    assert result == 193050