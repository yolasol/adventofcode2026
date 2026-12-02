# get the data (program)
with open("day2_test.txt") as f:
    program = f.read()

# set the waypoints (w)
waypoints = "roygbv"

# get the distance between two points in a set of waypoints
def get_distance(current: str, upcoming: str, w: str) -> int:
    if (w.index(upcoming) - w.index(current)) % len(w) == 0: # 0 is a complete cycle
        return len(w)

    return (w.index(upcoming) - w.index(current)) % len(w) # cycle around at however many waypoints there are

# get total distance travelled
def get_total_distance(instructions, w):
    distance = 0
    position = w[0] # start at the first waypoint
    for c in instructions:
        upcoming = w[(w.index(c)) % len(w)]
        distance += get_distance(position, upcoming, w)
        position = upcoming

    return distance

# part 1
def solve_part1():
    return get_total_distance(program, waypoints)

# find the furthest (= previous) waypoint
def find_furthest_waypoint(instructions:list, w:str, position:str) -> str:
    i = 0
    far = position
    while len(instructions) > 0 and far not in instructions:
        far = w[(w.index(position) - i) % len(w)]
        i += 1
    return far

# rearrange the program
def rearrange(instructions: str, w:str) -> str:
    steps = list(instructions)
    rearranged = ""
    x = "r"
    while len(steps) > 0:
        x = find_furthest_waypoint(steps, w, x)
        rearranged += x
        steps.remove(x)

    return rearranged

def solve_part2():
    new_program = rearrange(program, waypoints)

    return get_total_distance(new_program, waypoints)

if __name__ == "__main__":
    print(f"Part one: {solve_part1()}")
    print(f"Part two: {solve_part2()}")