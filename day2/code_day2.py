from pathlib import Path

WAYPOINTS = "roygbv"

INPUT_PATH = Path(__file__).parent / "inputs" / "input.txt"

def get_program(file_path: Path) -> str:
    return file_path.read_text().strip()

def get_waypoints_positions(waypoints: str) -> dict[str, int]:
    waypoints_positions = dict[str, int]()
    for index, waypoint in enumerate(waypoints):
        waypoints_positions[waypoint] = index
    return waypoints_positions

def get_waypoints_distance(waypoints: str) -> dict[str, int]:
    waypoints_positions = get_waypoints_positions(waypoints)
    waypoints_distance = dict[str, int]()
    for waypoint_start in waypoints:
        for waypoint_end in waypoints:
            if waypoints_positions[waypoint_start] >= waypoints_positions[waypoint_end]:
                waypoints_distance[f"{waypoint_start}{waypoint_end}"] = (len(waypoints) - waypoints_positions[waypoint_start]) + waypoints_positions[waypoint_end]
            else:
                waypoints_distance[f"{waypoint_start}{waypoint_end}"] = waypoints_positions[waypoint_end] - waypoints_positions[waypoint_start]
    return waypoints_distance

def get_travel_distance(program: str) -> int:
    waypoints_distance = get_waypoints_distance(WAYPOINTS)
    traveled_distance = waypoints_distance[f"{'r'}{program[0]}"]
    for i in range(len(program) - 1):
        waypoint_start = program[i]
        waypoint_end = program[i + 1]
        distance = waypoints_distance[f"{waypoint_start}{waypoint_end}"]
        traveled_distance += distance
    return traveled_distance

def optimize_program(program: str) -> str:
    return "".join(sorted(program, key=lambda x: 0 if x == WAYPOINTS[0] else len(WAYPOINTS) - WAYPOINTS.index(x)))

if __name__ == "__main__":
    program = get_program(INPUT_PATH)
    traveled_distance = get_travel_distance(program)
    print("Day 2 part 1 result:", traveled_distance)

    optimized_program = optimize_program(program)
    optimized_traveled_distance = get_travel_distance(optimized_program)
    print("Day 2 part 2 result:", optimized_traveled_distance)
