from common import Problem

INPUT = "input.txt"

class Day(Problem):
    def __init__(self, input_file: str):
        self.input_data = self.read_grid(input_file)
        self.find_trees()

    def find_trees(self):
        self.trees = []

        for y, row in enumerate(self.input_data):
            for x, cell in enumerate(row):
                if cell == "#":
                    self.trees.append({'x': x, 'y': y})

    def part1(self):
        result = 0

        # Search for trees on each row except the last one
        for tree in self.trees:
            x1 = tree['x']
            y1 = tree['y']

            row = list(filter(lambda t: t['y'] == y1 and t['x'] > x1, self.trees))

            # Look for squares formed by each tree in the row
            for next in row:
                # Check if there is a square of trees using the current and "next" tree in the row
                x2 = next['x']
                width = x2 - x1
                y2 = y1 + width
                vert = list(filter(lambda t: t['y'] == y2 and t['x'] == x1, self.trees))
                horz = list(filter(lambda t: t['y'] == y2 and t['x'] == x2, self.trees))
                if (vert and horz):
                    result += 1
 
        return result

    def part2(self):
        result = 0
        grid = self.input_data

        for tree in self.trees:
            x1 = tree['x']
            y1 = tree['y']

            for y2 in range(y1, len(grid)):
                y = y2 - y1
                row = list(filter(lambda t: t['y'] == y2 and t['x'] > x1, self.trees))

                for next in row:
                    x2 = next['x']
                    x = x2 - x1

                    x3 = x2 - y
                    y3 = y2 + x

                    x4 = x1 - y
                    y4 = y1 + x

                    if x3 < 0 or y3 < 0 or x4 < 0 or y4 < 0:
                        continue

                    try:
                        if grid[y3][x3] == "#" and grid[y4][x4] == "#":
                            result += 1
                            pass
                    except IndexError:
                        pass
         
        return result
    

def main():
    problem = Day(INPUT)
    print(f"Part 1: {problem.part1()}")
    print(f"Part 2: {problem.part2()}")

if __name__ == "__main__":
    main()