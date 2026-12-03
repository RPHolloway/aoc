from abc import ABC, abstractmethod

class Problem(ABC):
    def __init__(self, input_file: str):
        self.input_file = input_file
        self.input_data = self.read_input()

    def read_input(self):
        with open(self.input_file, "r") as file:
            return [line.strip() for line in file.readlines()]

    @abstractmethod
    def part1(self):
        pass

    @abstractmethod
    def part2(self):
        pass

    def run(self):
        print(f"Part 1: {self.part1()}")
        print(f"Part 2: {self.part2()}")