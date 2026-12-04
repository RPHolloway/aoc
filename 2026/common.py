from abc import ABC, abstractmethod

class Problem(ABC):
    def __init__(self, input_file: str):
        self.input_data = self.read_input(input_file)

    def read_input(self, input_file: str):
        with open(input_file, "r") as file:
            return [line.strip() for line in file.readlines()]

    def read_grid(self, input_file: str):
        with open(input_file, "r") as file:
            return [list(line.strip()) for line in file.readlines()]

    @abstractmethod
    def part1(self):
        pass

    @abstractmethod
    def part2(self):
        pass

    def run(self):
        print(f"Part 1: {self.part1()}")
        print(f"Part 2: {self.part2()}")