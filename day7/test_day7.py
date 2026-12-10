from pathlib import Path

from day7 import code_day7

INPUT_PATH = Path(__file__).parent / "inputs" / "test_input.txt"

def test_test_shovel_in_universe():
    universe = code_day7.parse_universe(INPUT_PATH)
    shovel = universe.get_object_coordinates("SHOVEL")
    assert shovel == (10185, 13797)