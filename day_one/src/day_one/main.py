import math


def read_input() -> list[int]:
    path = "/Users/nobel/projects/advent_of_code_2026/day_one/data/input.txt"
    with open(path) as f:
        lines = [int(line.strip()) for line in f]
    return sorted(lines)


def find_three_most_common(ids: list[int]):
    prev_id: int | None = None
    current_count: int = 0
    most_common_ids: list[dict] = []
    for id in ids:
        if id == prev_id:
            current_count += 1
        else:
            if current_count != 0:
                if len(most_common_ids) < 3:
                    most_common_ids.append({"id": prev_id, "count": current_count})
                else:
                    min_count = min(d["count"] for d in most_common_ids)
                    print(min_count)
                    if current_count > min_count:
                        most_common_ids = [
                            d for d in most_common_ids if d["count"] != min_count
                        ] + [{"id": prev_id, "count": current_count}]
            current_count = 1
        prev_id = id
    total = math.prod(d["id"] for d in most_common_ids)
    print("most_common_ids: %s", most_common_ids)
    print("total: %v", total)


def find_three_least_common(ids: list[int]):
    prev_id: int | None = None
    current_count: int = 0
    most_common_ids: list[dict] = []

    for i, id in enumerate(ids):
        if id == prev_id:
            current_count += 1

        else:
            if current_count != 0:
                if len(most_common_ids) < 3:
                    most_common_ids.append({"id": prev_id, "count": current_count})
                else:
                    max_count = max(d["count"] for d in most_common_ids)
                    print(max_count)
                    if current_count < max_count:
                        most_common_ids = [
                            d for d in most_common_ids if d["count"] != max_count
                        ] + [{"id": prev_id, "count": current_count}]
            current_count = 1
        print(most_common_ids)
        prev_id = id
    total = math.prod(d["id"] for d in most_common_ids)
    print("most_common_ids: %s", most_common_ids)
    print("total: %v", total)


def main():
    # ids = sorted(
    #     [
    #         57,
    #         57,
    #         55,
    #         57,
    #         76,
    #         78,
    #         57,
    #         45,
    #         43,
    #         78,
    #         43,
    #         76,
    #         43,
    #         78,
    #         57,
    #         45,
    #         57,
    #         76,
    #         43,
    #         43,
    #         76,
    #     ]
    # )
    ids: list[int] = read_input()
    # find_three_most_comon(ids)
    find_three_least_common(ids + [10000000000000000000000000])


if __name__ == "__main__":
    main()
