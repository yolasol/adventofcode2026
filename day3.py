from itertools import combinations

# get the data
with open("day3_input.txt") as f:
    data = [line for line in f.read().splitlines()]

# only save coordinates if tree
def find_trees(input_data:list) -> set[tuple[int, int]]:
    trees = []

    for row, line in enumerate(input_data):
        for col, char in enumerate(line):
            if char == "#":
                trees.append((row, col))

    return set(trees)

# find squares by comparing each pairwise combination of rows
def find_squares(trees: set[tuple[int, int]]) -> int:
    squares = 0
    rows = {}

    for row, col in trees: # make a dictionary of row: columns with trees
        rows.setdefault(row, set()).add(col) # if row doesn't exist, setdefault creates an empty set

    for (row1, col1), (row2, col2) in combinations(sorted(rows.items()), 2):
        common = col1 & col2
        for col1, col2 in combinations(sorted(common), 2):
            if row2 - row1 == col2 - col1: # making sure I'm counting squares, not rectangles
                squares += 1

    return squares

# find squares by finding pairs of trees and checking perpendicular lines
def find_all_squares(trees: set[tuple[int, int]]) -> int:
    squares = set()

    for (row1, col1), (row2, col2) in combinations(trees, 2): # find distance between pairs of trees
        dr = row2 - row1
        dc = col2 - col1
        for rotated_dr, rotated_dc in ((-dc, dr), (dc, -dr)): # check corners for all rotations, using frozenset to make a set of sets
            corners = frozenset((
                (row1, col1),
                (row2, col2),
                (row1 + rotated_dr, col1 + rotated_dc),
                (row2 + rotated_dr, col2 + rotated_dc)
            ))
            if corners.issubset(trees): # are all corners trees?
                squares.add(corners)

    return len(squares)

# solutions
trees = find_trees(data)

# part 1
def solve_part1():
    return find_squares(trees)

# part 2
def solve_part2():
    return find_all_squares(trees)

if __name__ == "__main__":
    print(f"Part 1: {solve_part1()}")
    print(f"Part 2: {solve_part2()}")
