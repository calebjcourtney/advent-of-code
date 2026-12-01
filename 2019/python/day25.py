import re
from collections import deque

from intcode import Intcode
from utils import get_data

OPPOSITE = {"north": "south", "south": "north", "east": "west", "west": "east"}
DANGER = ("Alert!", "lighter", "heavier", "ejected")


def read_prompt(machine, max_chars=20000, max_steps=1_000_000):
    chars = []
    while len(chars) < max_chars:
        value = machine.run_to_output(max_steps=max_steps)
        if value is None or machine.stuck:
            return "".join(chars), False
        chars.append(chr(value))
        if len(chars) >= 9 and "".join(chars[-9:]) == "Command?\n":
            return "".join(chars), True
    return "".join(chars), False


def send(machine, command, max_steps=1_000_000):
    for char in command + "\n":
        machine.add_input(ord(char))
    return read_prompt(machine, max_steps=max_steps)


def parse_room(text):
    match = re.search(r"== (.+?) ==", text)
    if match is None:
        raise ValueError(text)
    name = match.group(1)
    doors = []
    items = []
    mode = None
    for line in text.splitlines():
        if line.startswith("Doors here lead:"):
            mode = "doors"
        elif line.startswith("Items here:"):
            mode = "items"
        elif line.startswith("- "):
            if mode == "doors":
                doors.append(line[2:])
            elif mode == "items":
                items.append(line[2:])
        elif line.strip() == "":
            mode = None
    return name, doors, items


def blocked(text, ok):
    return (not ok) or any(word in text for word in DANGER)


def explore(program):
    machine = Intcode(program)
    text, ok = read_prompt(machine)
    if not ok:
        raise RuntimeError(text)

    start, doors, items = parse_room(text)
    graph = {start: {}}
    room_doors = {start: doors}
    items_at = {start: items}
    machines = {start: machine}
    checkpoint = None
    queue = deque([start])
    seen = {start}

    while queue:
        room = queue.popleft()
        for door in room_doors[room]:
            if door in graph[room]:
                continue
            trial = machines[room].clone()
            text, ok = send(trial, door)
            if blocked(text, ok):
                checkpoint = (room, door)
                continue
            new_room, new_doors, new_items = parse_room(text)
            graph[room][door] = new_room
            graph.setdefault(new_room, {})
            graph[new_room][OPPOSITE[door]] = room
            if new_room in seen:
                continue
            seen.add(new_room)
            machines[new_room] = trial
            room_doors[new_room] = new_doors
            items_at[new_room] = new_items
            queue.append(new_room)

    if checkpoint is None:
        raise RuntimeError("security checkpoint not found")
    return start, graph, items_at, checkpoint


def path_between(graph, start, goal):
    queue = deque([(start, [])])
    seen = {start}
    while queue:
        room, path = queue.popleft()
        if room == goal:
            return path
        for door, nxt in graph[room].items():
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, path + [door]))
    raise ValueError(f"no path from {start} to {goal}")


def immobilized(text):
    return "can't move" in text or "stuck" in text.lower()


def safe_item(program, path, item):
    machine = Intcode(program)
    text, ok = read_prompt(machine)
    if not ok:
        return False
    for step in path:
        text, ok = send(machine, step)
        if not ok or immobilized(text):
            return False
    text, ok = send(machine, f"take {item}", max_steps=100_000)
    if not ok or machine.halted or machine.stuck or "Command?" not in text or immobilized(text):
        return False
    if path:
        text, ok = send(machine, OPPOSITE[path[-1]])
        if not ok or immobilized(text):
            return False
    return True


def password(program):
    start, graph, items_at, (checkpoint, floor_door) = explore(program)
    carried = []
    for room, items in items_at.items():
        path = path_between(graph, start, room)
        for item in items:
            if safe_item(program, path, item):
                carried.append((item, room))

    machine = Intcode(program)
    read_prompt(machine)
    current = start
    for item, room in carried:
        for step in path_between(graph, current, room):
            text, ok = send(machine, step)
            if not ok:
                raise RuntimeError(text)
        text, ok = send(machine, f"take {item}")
        if not ok:
            raise RuntimeError(text)
        current = room

    for step in path_between(graph, current, checkpoint):
        text, ok = send(machine, step)
        if not ok:
            raise RuntimeError(text)

    inventory = [item for item, _ in carried]
    base = machine.clone()
    for mask in range(1 << len(inventory)):
        trial = base.clone()
        for index, item in enumerate(inventory):
            if mask & (1 << index) == 0:
                text, ok = send(trial, f"drop {item}")
                if not ok:
                    raise RuntimeError(text)
        text, ok = send(trial, floor_door, max_steps=100_000)
        if "Alert!" in text or "lighter" in text or "heavier" in text:
            continue
        numbers = re.findall(r"\d+", text)
        if numbers:
            return int(numbers[-1])
    raise RuntimeError("no item combination opened the airlock")


def main():
    print(password(get_data("25")))


if __name__ == "__main__":
    main()
