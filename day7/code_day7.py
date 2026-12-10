from pathlib import Path
import re
import warnings

INPUT_PATH = Path(__file__).parent / "inputs" / "input.txt"

class MappedUniverse:
    object_universe: ObjectUniverse
    object_map: dict[tuple[int, int], SituatedObject]

    def __init__(self) -> None:
        self.object_universe = ObjectUniverse()
        self.object_map = dict()

    def add_object(self, instruction: str) -> None:
        self.object_universe.add_object(instruction)

    def get_object_coordinates(self, name: str) -> tuple[int, int]:
        return self.object_universe.get_object_coordinates(name)

    def validate_and_map(self) -> None:
        for object in self.object_universe.objects:
            try:
                self.object_map[self.object_universe.get_object_coordinates(object)] = self.object_universe.get_object(object)
            except NameError as e:
                warnings.warn(f"Object {object} is relied upon but not defined\n{e}", UserWarning)
        return

    def get_map(self) -> dict[tuple[int, int], SituatedObject]:
        self.validate_and_map()
        return self.object_map

class ObjectUniverse:
    objects: dict[str, SituatedObject]

    def __init__(self) -> None:
        self.objects = dict()

    def add_object(self, instruction: str) -> None:
        object = SituatedObject(self, instruction)
        self.objects[object.name] = object

    def get_object(self, name: str) -> SituatedObject:
        return self.objects[name]

    def get_object_coordinates(self, name: str) -> tuple[int, int]:
        if name not in self.objects:
            raise NameError(f"{name} not difined in this universe")
        return self.objects[name].get_coordinates()


class SituatedObject:
    INPUT_SPLIT = " is "
    DIRECT_KEY_WORD = "at"
    REFERENCE_KEY_WORD = "from"
    BETWEEN_KEY_WORD = "between"

    universe: ObjectUniverse

    name: str
    hint: str
    coordinates: tuple[int, int]
    resolved: bool

    def __init__(self, universe: ObjectUniverse, input: str) -> None:
        self.name, self.hint = input.split(self.INPUT_SPLIT)
        self.universe = universe
        self.resolved = False

    def resolve_direct(self) -> None:
        x, y = map(int, re.findall(r"-?\d+", self.hint))
        self.coordinates = (x, y)
        return

    def resolve_reference(self) -> None:
        dx, dy = map(int, re.findall(r"[+-]?\d+", self.hint))
        ref_name = self.hint.split()[-1]
        x, y = self.universe.get_object_coordinates(ref_name)
        self.coordinates = (x + dx, y + dy)
        return

    def resolve_between(self) -> None:
        *_, a, _, b = self.hint.split()
        a_coords = self.universe.get_object_coordinates(a)
        b_coords = self.universe.get_object_coordinates(b)
        self.coordinates = (int((a_coords[0] + b_coords[0]) / 2), int((a_coords[1] + b_coords[1]) / 2))
        return

    def resolve(self) -> bool:
        if self.DIRECT_KEY_WORD in self.hint:
            self.resolve_direct()
            return True
        elif self.REFERENCE_KEY_WORD in self.hint:
            self.resolve_reference()
            return True
        elif self.BETWEEN_KEY_WORD in  self.hint:
            self.resolve_between()
            return True
        return False

    def get_coordinates(self) -> tuple[int, int]:
        if not self.resolved:
            self.resolve()
        return self.coordinates

def parse_universe(file_path: Path) -> MappedUniverse:
    universe = MappedUniverse()
    with open(file_path) as f:
        for line in f:
            universe.add_object(line)
    return universe

def get_X_coords(map: dict[tuple[int, int], SituatedObject]) -> tuple[int, int]:
    for coord in map:
        if (coord[0] - 1, coord[1] - 1) in map and (coord[0] + 1, coord[1] - 1) in map and (coord[0] - 1, coord[1] + 1) in map and (coord[0] + 1, coord[1] + 1) in map:
            return coord
    raise Exception("No X in map")

if __name__ == "__main__":
    universe = parse_universe(INPUT_PATH)
    print("Day 7 part 1 result: ", universe.get_object_coordinates("SHOVEL"))
    print("Day 7 part 2 result: ", get_X_coords(universe.get_map()))
