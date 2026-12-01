from utils import get_line_data
from utils import timeit

from collections import Counter
import re

solo_tower_pattern = re.compile(r"(\w+) \((\d+)\)")
parent_tower_pattern = re.compile(r"(\w+) \((\d+)\) -> ([\w,\s]+)")


class Tower:
    def __init__(self, name, weight, children = []):
        self.parent = None
        self.name = name
        self.weight = weight
        self.children = children
        for child in self.children:
            child.parent = self

    @property
    def siblings(self) -> list[Tower]:
        return [child for child in self.parent.children if child != self]

    @property
    def full_weight(self):
        return self.weight + sum(child.full_weight for child in self.children)

    @property
    def is_balanced(self):
        unique_weights = {child.full_weight for child in self.children}
        return len(unique_weights) == 1

    @property
    def unbalanced_child(self):
        if self.is_balanced:
            return None

        c = Counter(child.full_weight for child in self.children)
        weight, count = c.most_common()[-1]
        for child in self.children:
            if child.full_weight == weight:
                return child


def parse_data(data) -> list[Tower]:
    tower_data: list[Tower] = []
    base_data = data.copy()
    while base_data:
        line = base_data.pop(0)
        if "->" not in line:
            m = solo_tower_pattern.match(line)
            name = m.group(1)
            weight = int(m.group(2))
            tower_data.append(Tower(name, weight))

        else:
            m = parent_tower_pattern.match(line)
            name = m.group(1)
            weight = int(m.group(2))
            children = m.group(3).split(', ')
            if not all(c1 in [c2.name for c2 in tower_data] for c1 in children):
                base_data.append(line)
                continue

            children_towers = []
            for child in tower_data:
                if child.name in children:
                    children_towers.append(child)

            parent_tower = Tower(name, weight, children_towers)
            tower_data.append(parent_tower)

    for tower in tower_data:
        if tower.parent is None:
            return tower

@timeit
def part_two(cur_tower):
    parent_tower = None
    while not cur_tower.is_balanced:
        next_tower = cur_tower.unbalanced_child
        parent_tower = cur_tower
        cur_tower = next_tower

    target_weight = cur_tower.siblings[0].full_weight
    diff = target_weight - cur_tower.full_weight
    correct_weight = cur_tower.weight + diff

    return correct_weight


@timeit
def main():
    data = get_line_data("07")
    tower = parse_data(data)

    p1_result = tower.name
    print(p1_result)

    p2_result = part_two(tower)
    print(p2_result)
