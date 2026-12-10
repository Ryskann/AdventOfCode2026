from pathlib import Path

INPUT_PATH = Path(__file__).parent / "inputs" / "input.txt"

# PART 1 ----------------------------------------------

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

# PART 2 ----------------------------------------------

ID_1_COORDINATES: tuple[int, int] = (47, 30)
ID_2_COORDINATES: tuple[int, int] = (29, 59)
ID_3_COORDINATES: tuple[int, int] = (56, 35)

def get_orthogonal_distance(
        map: dict[int, set[int]],
        frontier: set[int],
        current_distance: int,
        already_seen: set[int],
        target: int
        ) -> int:
    next_frontier: set[int] = set()
    for element in frontier:
        if element not in already_seen:
            if element == target:
                return current_distance
            next_frontier.update(map[element])
            already_seen.add(element)
    return get_orthogonal_distance(map, next_frontier, current_distance + 1, already_seen, target)

def get_orthogonal_distance_between_two_lights(map: dict[int, set[int]], a: int, b: int) -> int:
    return get_orthogonal_distance(map, set([a]), 0, set(), b)

def get_orthogonal_disatance_between_two_coordinates(a: tuple[int, int], b: tuple[int, int]) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def triangulate(map: dict[int, set[int]],target: int, beacon1_coords: tuple[int, int], beacon2_coords: tuple[int, int], beacon3_coords: tuple[int, int]) -> set[tuple[int, int]]:
    distance_b1_t = get_orthogonal_distance_between_two_lights(map, 1, target) 
    distance_b2_t = get_orthogonal_distance_between_two_lights(map, 2, target)
    distance_b3_t = get_orthogonal_distance_between_two_lights(map, 3, target)

    # Closest beacon --- minimum losange size
    beacons = [
        (distance_b1_t, beacon1_coords),
        (distance_b2_t, beacon2_coords),
        (distance_b3_t, beacon3_coords)
    ]
    closest_distance, closest_coords = min(beacons, key=lambda b: b[0])

    # Candidates --- candidates on the losange
    candidates: set[tuple[int, int]] = set()
    for dx in range(closest_distance + 1):
        dy = closest_distance - dx
        candidates.update({
            (closest_coords[0] + dx, closest_coords[1] + dy),
            (closest_coords[0] + dx, closest_coords[1] - dy),
            (closest_coords[0] - dx, closest_coords[1] + dy),
            (closest_coords[0] - dx, closest_coords[1] - dy),
        })

    # Check for good candidates in losange
    valid_candidates: set[tuple[int, int]] = set() #multiple candidates due to the shape
    for candidate in candidates:
        if get_orthogonal_disatance_between_two_coordinates(beacon1_coords, candidate) == distance_b1_t and get_orthogonal_disatance_between_two_coordinates(beacon2_coords, candidate) == distance_b2_t and get_orthogonal_disatance_between_two_coordinates(beacon3_coords, candidate) == distance_b3_t:
            valid_candidates.add(candidate)

    return valid_candidates


# RESULT ----------------------------------------------

if __name__ == "__main__":
    map = get_map(INPUT_PATH)
    corners = get_corners(map)
    distance_from_corner = get_orthogonal_distance_to_corner(map, corners)
    print("Day 6 part 1 result:", distance_from_corner[max(distance_from_corner)])

    target_coords = triangulate(map, 2026, ID_1_COORDINATES, ID_2_COORDINATES, ID_3_COORDINATES)
    print("Day 6 part 2 result in :", target_coords)
