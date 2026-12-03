from pathlib import Path

from day3 import code_day3

def test_1_square():
    path = Path(__file__).parent / "inputs" / "1_square" / "test_input_1.txt"
    map = code_day3.get_map(path)
    result = code_day3.count_tree_square(map)
    assert result == 1

    path = Path(__file__).parent / "inputs" / "1_square" / "test_input_2.txt"
    map = code_day3.get_map(path)
    result = code_day3.count_tree_square(map)
    assert result == 1

    path = Path(__file__).parent / "inputs" / "1_square" / "test_input_3.txt"
    map = code_day3.get_map(path)
    result = code_day3.count_tree_square(map)
    assert result == 1

def test_2_square():
    path = Path(__file__).parent / "inputs" / "2_square" / "test_input_1.txt"
    map = code_day3.get_map(path)
    result = code_day3.count_tree_square(map)
    assert result == 2

    path = Path(__file__).parent / "inputs" / "2_square" / "test_input_2.txt"
    map = code_day3.get_map(path)
    result = code_day3.count_tree_square(map)
    assert result == 2

    path = Path(__file__).parent / "inputs" / "2_square" / "test_input_3.txt"
    map = code_day3.get_map(path)
    result = code_day3.count_tree_square(map)
    assert result == 2

def test_5_square():
    path = Path(__file__).parent / "inputs" / "5_square" / "test_input.txt"
    map = code_day3.get_map(path)
    result = code_day3.count_tree_square(map)
    assert result == 5

def test_30_square():
    path = Path(__file__).parent / "inputs" / "30_square" / "test_input.txt"
    map = code_day3.get_map(path)
    result = code_day3.count_tree_square(map)
    assert result == 30

def test_1_rotated_square():
    path = Path(__file__).parent / "inputs" / "1_rotated_square" / "test_input_1.txt"
    map = code_day3.get_map(path)
    result = code_day3.count_tree_square(map, rotated=True)
    assert result == 1

    path = Path(__file__).parent / "inputs" / "1_rotated_square" / "test_input_2.txt"
    map = code_day3.get_map(path)  
    result = code_day3.count_tree_square(map, rotated=True)
    assert result == 1

    path = Path(__file__).parent / "inputs" / "1_rotated_square" / "test_input_3.txt"
    map = code_day3.get_map(path)
    result = code_day3.count_tree_square(map, rotated=True)
    assert result == 1

def test_5_rotated_square():
    path = Path(__file__).parent / "inputs" / "5_rotated_square" / "test_input.txt"
    map = code_day3.get_map(path)
    result = code_day3.count_tree_square(map, rotated=True)
    assert result == 5

def test_6_rotated_square():
    path = Path(__file__).parent / "inputs" / "6_rotated_square" / "test_input_1.txt"
    map = code_day3.get_map(path)
    result = code_day3.count_tree_square(map, rotated=True)
    assert result == 6

    path = Path(__file__).parent / "inputs" / "6_rotated_square" / "test_input_2.txt"
    map = code_day3.get_map(path)
    result = code_day3.count_tree_square(map, rotated=True)
    assert result == 6

def test_196_rotated_square():
    path = Path(__file__).parent / "inputs" / "196_rotated_square" / "test_input.txt"
    map = code_day3.get_map(path)
    result = code_day3.count_tree_square(map, rotated=True)
    assert result == 196
