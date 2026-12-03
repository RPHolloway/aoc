from common import Problem

INPUT = "input.txt"

class Day(Problem):
    def __init__(self, input_file):
        super().__init__(input_file)

    def read_input(self):
        input = super().read_input()
        return list(input[0])
    
    def part1(self):
        result = 0
        instructions = self.input_data
        waypoints = list("roygbv")
        cursor = 0

        for i in instructions:
            next = waypoints.index(i)
            if next > cursor:
                result += next - cursor
            else:
                result += len(waypoints) - cursor + next

            cursor = next

        return result

    def part2(self):
        result = 0
        instructions = self.input_data
        waypoints = list("rvbgyo")

        insruction_count = {}
        for i in instructions:
            if i not in insruction_count:
                insruction_count[i] = 1
            else:
                insruction_count[i] += 1

        next = 0
        for i in waypoints:
            if i in insruction_count:
                result += len(waypoints) - next
                result += (insruction_count[i] - 1) * len(waypoints)
                next = 0

            next += 1

        return result
    

def main():
    problem = Day(INPUT)
    print(f"Part 1: {problem.part1()}")
    print(f"Part 2: {problem.part2()}")

if __name__ == "__main__":
    main()