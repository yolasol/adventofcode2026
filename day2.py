from collections import Counter

# get the data (program)
with open("day2_input.txt") as f:
    program = f.read()

# set the waypoints (w)
waypoints = "roygbv"

# get the distance between two points in a set of waypoints
def get_distance(current: str, upcoming: str, w: str) -> int:
    return (w.index(upcoming) - w.index(current) - 1) % len(w) + 1

# get total distance travelled
def get_total_distance(instructions, w):
    distance = 0
    position = w[0] # start at the first waypoint
    for c in instructions:
        distance += get_distance(position, c, w)
        position = c

    return distance

# part 1
def solve_part1():
    return get_total_distance(program, waypoints)

# rearrange the program
def i_r_idiot(instructions:str, w: str) -> str:
    steps = Counter(instructions)
    rearranged = [] # strings are immutable so use a temporary list for efficiency

    for waypoint in w[0] + w[:0:-1]: # start at 'r' and then work backwards (the furthest waypoint is always the same one (full cycle) or the one before it)
        rearranged.append(waypoint * steps[waypoint])

    return "".join(rearranged)

def solve_part2():
    new_program = i_r_idiot(program, waypoints)

    return get_total_distance(new_program, waypoints)


if __name__ == "__main__":
    print(f"Part one: {solve_part1()}")
    print(f"Part two: {solve_part2()}")
