from common import Problem

INPUT = "input.txt"

class Day1(Problem):
    def read_input(self):
        input = super().read_input()
        return [int(x) for x in input]

    def count_containers(self):
        container_ids = self.input_data
        containers = {}

        for container_id in container_ids:
            if container_id not in containers:
                containers[container_id] = 1
            else:
                containers[container_id] += 1

        return containers
    
    def part1(self):
        containers = self.count_containers()
        containers = dict(sorted(containers.items(), key=lambda x: x[1], reverse=True))

        result = 1
        for container_id in list(containers.keys())[:3]:
            result *= container_id

        return result

    def part2(self):
        containers = self.count_containers()
        containers = dict(sorted(containers.items(), key=lambda x: x[1]))

        result = 1
        for container_id in list(containers.keys())[:3]:
            result *= container_id

        return result
    

def main():
    problem = Day1(INPUT)
    print(f"Part 1: {problem.part1()}")
    print(f"Part 2: {problem.part2()}")

if __name__ == "__main__":
    main()