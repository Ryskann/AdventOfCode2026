from pathlib import Path

from day2 import code_day2

test_file_path_1 = Path(__file__).parent / "inputs" / "test_input_1.txt"
test_file_path_2 = Path(__file__).parent / "inputs" / "test_input_2.txt"
test_file_path_3 = Path(__file__).parent / "inputs" / "test_input_3.txt"

def test_get_waypoints_distance():
    waypoints = code_day2.WAYPOINTS
    result = code_day2.get_waypoints_distance(waypoints)
    assert result["yg"] == 1
    assert result["vr"] == 1
    assert result["rr"] == 6
    assert result["bg"] == 5

def test_get_travel_distance():
    program = code_day2.get_program(test_file_path_1)
    result = code_day2.get_travel_distance(program)
    assert result == 11

    program = code_day2.get_program(test_file_path_2)
    result = code_day2.get_travel_distance(program)
    assert result == 30

    program = code_day2.get_program(test_file_path_3)
    result = code_day2.get_travel_distance(program)
    assert result == 35

def test_optimize_program():
    program = code_day2.get_program(test_file_path_1)
    result = code_day2.optimize_program(program)
    assert result == "rvbgyo"

    program = code_day2.get_program(test_file_path_2)
    result = code_day2.optimize_program(program)
    assert result == "rvbgyo"

    program = code_day2.get_program(test_file_path_3)
    result = code_day2.optimize_program(program)
    assert result == "vvvvvv"

    program = "rybryb"
    result = code_day2.optimize_program(program)
    assert result == "rrbbyy"

    program = "vrvbvg"
    result = code_day2.optimize_program(program)
    assert result == "rvvvbg"

def test_get_travel_distance_after_optimization():
    program = "rybryb"
    optimized_program = code_day2.optimize_program(program)
    result = code_day2.get_travel_distance(optimized_program)
    assert result == 32

    program = "vrvbvg"
    optimized_program = code_day2.optimize_program(program)
    result = code_day2.get_travel_distance(optimized_program)
    assert result == 33

    program = "groovyyoyo"
    optimized_program = code_day2.optimize_program(program)
    result = code_day2.get_travel_distance(optimized_program)
    assert result == 55

    program = "roygbvroygbvroygbv"
    optimized_program = code_day2.optimize_program(program)
    result = code_day2.get_travel_distance(optimized_program)
    assert result == 103

