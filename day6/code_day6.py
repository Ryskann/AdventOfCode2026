from pathlib import Path

INPUT_PATH = Path(__file__).parent / "inputs" / "input.txt"

def get_map(file_path: Path) -> dict[int, set[int]]:
    map: dict[int, set[int]] = dict()
    with open(file_path) as f:
        for line in f:
            light = int(line.split("-")[0])
            connections = set([int(c) for c in line.split("-")[1].split(",")])
            #add one way
            if light in map:
                map[light].update(connections)
            else:
                map[light] = connections
            #add the other way
            for c in connections:
                if c in map:
                    map[c].add(light)
                else:
                    map[c] = set([light])
    return map

def get_corners(map: dict[int, set[int]]) -> set[int]:
    corners: set[int] = set()
    for light in map:
        if len(map[light]) == 2:
            corners.add(light)
    return corners

def record_distance_from_corner(
        map: dict[int, set[int]],
        current_lights: set[int],
        current_distance: int,
        recorded_lights: set[int],
        distance_from_corner: dict[int, int]
        ) -> dict[int, int] :
    next_lights: set[int] = set()
    for light in current_lights:
        if light not in recorded_lights:
            distance_from_corner[current_distance] = light
            next_lights.update(map[light])
            recorded_lights.add(light)
    if len(next_lights) == 0:
        return distance_from_corner
    else:
        return record_distance_from_corner(map, next_lights, current_distance + 1, recorded_lights, distance_from_corner)
    

def get_orthogonal_distance_to_corner(map: dict[int, set[int]], corners: set[int]) -> dict[int, int]:
    distance_to_corner: dict[int, int] = dict()
    return record_distance_from_corner(map, corners, 0, set(), distance_to_corner)

if __name__ == "__main__":
    map = get_map(INPUT_PATH)
    corners = get_corners(map)
    distance_from_corner = get_orthogonal_distance_to_corner(map, corners)
    print("Day 6 part 1 result:", distance_from_corner[max(distance_from_corner)])