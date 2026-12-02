from collections import Counter
import math

# import the data as a list of integers
with open("day1_input.txt") as f:
    data = [int(line) for line in f.read().splitlines()]

# find the most common ids: get the first three numbers
def find_most_common(numbers: list, limit: int = None) -> list:
    nums = Counter(numbers)

    return [number for number, nums in nums.most_common(limit)]

# find the least common ids: reverse the list and then get the first three numbers
def find_least_common(numbers: list, limit: int = None) -> list:
    nums = Counter(numbers)

    return [number for number, count in nums.most_common()[::-1][:limit]]

print(find_most_common(data, 3))
print(find_least_common(data, 3))

# part 1: multiply the three most common ids
def solve_part1():
    return math.prod(find_most_common(data, 3))

# part 2: multiply the three least common ids
def solve_part2():
    return math.prod(find_least_common(data, 3))


# solve ALL the things!
if __name__ == "__main__":
    print(f"Part one: {solve_part1()}")
    print(f"Part two: {solve_part2()}")