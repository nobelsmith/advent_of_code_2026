# sample
# A robot with program roygbv would travel a total distance of 11.
# A robot with program vbgyor would travel a total distance of 30.
# A robot with program vvvvvv would travel a total distance of 35.

waypoints: list[str] = ["r", "o", "y", "g", "b", "v"]


def read_program():
    with open(
        "/Users/nobelsmith/projects/advent_of_code_2026/day_two/data/input.txt"
    ) as f:
        return f.readline().strip()


def travel_distance(program: str) -> int:
    print(program)
    prior_instruction: str = "r"
    total_count = 0
    for instruction in program:
        print("instruction ", instruction, "prior_instruction ", prior_instruction)
        start: int = waypoints.index(prior_instruction)
        print("start", start)
        for i, v in enumerate(range(len(waypoints))):
            waypoint: str = waypoints[(start + v + 1) % len(waypoints)]
            if waypoint == instruction:
                total_count += i + 1
                print("hit ", total_count)
        prior_instruction = instruction
        print("total ", total_count)
    return total_count


def rearrage_program(program: str) -> str:
    ranked_waypoints: list[str] = build_rank_waypoints()
    index_map: dict[str, int] = {item: i for i, item in enumerate(ranked_waypoints)}
    new_program: list[str] = sorted(program, key=lambda x: index_map[x])
    return "".join(new_program)


def build_rank_waypoints() -> list[str]:
    ranked_waypoints: list[str] = [waypoints[0]]
    ranked_waypoints.extend(reversed(waypoints[1:]))
    return ranked_waypoints


def main():
    program = read_program()
    # program = "roygbv"
    # travel_distance(program)
    new_program: str = rearrage_program(program)
    print(f"distance: {travel_distance(program=new_program)}")


if __name__ == "__main__":
    main()
