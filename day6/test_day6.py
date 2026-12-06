from pathlib import Path

from day6 import code_day6

test_file_path = Path(__file__).parent / "inputs" / "test_input.txt"

def test_finfing_center_point():
    map = code_day6.get_map(test_file_path)
    corners = code_day6.get_corners(map)
    distance_from_corner = code_day6.get_orthogonal_distance_to_corner(map, corners)
    assert distance_from_corner[max(distance_from_corner)] == 6
