from collections import deque


class Intcode:
    """Intcode VM with parameter modes, relative addressing, and pausable I/O."""

    def __init__(self, program, inputs=None):
        if isinstance(program, str):
            program = [int(part) for part in program.strip().split(",") if part != ""]
        self.mem = list(program)
        self.ip = 0
        self.rel = 0
        self.inputs = deque(inputs or [])
        self.outputs = deque()
        self.halted = False
        self.waiting = False
        self.stuck = False

    def clone(self):
        other = Intcode([])
        other.mem = self.mem.copy()
        other.ip = self.ip
        other.rel = self.rel
        other.inputs = deque(self.inputs)
        other.outputs = deque(self.outputs)
        other.halted = self.halted
        other.waiting = self.waiting
        other.stuck = self.stuck
        return other

    def add_input(self, value):
        self.inputs.append(value)
        self.waiting = False
        self.stuck = False

    def _get(self, addr):
        if addr < 0:
            raise IndexError(addr)
        if addr >= len(self.mem):
            return 0
        return self.mem[addr]

    def _set(self, addr, value):
        if addr < 0:
            raise IndexError(addr)
        if addr >= len(self.mem):
            self.mem.extend([0] * (addr - len(self.mem) + 1))
        self.mem[addr] = value

    def _mode(self, instr, offset):
        return (instr // (10 ** (offset + 1))) % 10

    def _read(self, instr, offset):
        mode = self._mode(instr, offset)
        raw = self._get(self.ip + offset)
        if mode == 0:
            return self._get(raw)
        if mode == 1:
            return raw
        if mode == 2:
            return self._get(self.rel + raw)
        raise ValueError(f"bad parameter mode {mode}")

    def _write_addr(self, instr, offset):
        mode = self._mode(instr, offset)
        raw = self._get(self.ip + offset)
        if mode == 0:
            return raw
        if mode == 2:
            return self.rel + raw
        raise ValueError(f"bad write mode {mode}")

    def _step(self, stop_on_output):
        instr = self._get(self.ip)
        op = instr % 100

        if op == 99:
            self.halted = True
            return None
        if op == 1:
            self._set(self._write_addr(instr, 3), self._read(instr, 1) + self._read(instr, 2))
            self.ip += 4
        elif op == 2:
            self._set(self._write_addr(instr, 3), self._read(instr, 1) * self._read(instr, 2))
            self.ip += 4
        elif op == 3:
            if not self.inputs:
                self.waiting = True
                return None
            self._set(self._write_addr(instr, 1), self.inputs.popleft())
            self.ip += 2
        elif op == 4:
            value = self._read(instr, 1)
            self.outputs.append(value)
            self.ip += 2
            if stop_on_output:
                return value
        elif op == 5:
            if self._read(instr, 1) != 0:
                self.ip = self._read(instr, 2)
            else:
                self.ip += 3
        elif op == 6:
            if self._read(instr, 1) == 0:
                self.ip = self._read(instr, 2)
            else:
                self.ip += 3
        elif op == 7:
            less = self._read(instr, 1) < self._read(instr, 2)
            self._set(self._write_addr(instr, 3), 1 if less else 0)
            self.ip += 4
        elif op == 8:
            equal = self._read(instr, 1) == self._read(instr, 2)
            self._set(self._write_addr(instr, 3), 1 if equal else 0)
            self.ip += 4
        elif op == 9:
            self.rel += self._read(instr, 1)
            self.ip += 2
        else:
            raise ValueError(f"unknown opcode {op} at {self.ip}")
        return None

    def run(self, max_steps=None):
        """Run until the program halts or blocks on input."""
        steps = 0
        self.waiting = False
        while not self.halted and not self.waiting:
            if max_steps is not None:
                steps += 1
                if steps > max_steps:
                    self.stuck = True
                    return
            self._step(stop_on_output=False)

    def run_to_output(self, max_steps=None):
        """Run until one output, a halt, or an input block. Return the output or None."""
        steps = 0
        self.waiting = False
        while not self.halted and not self.waiting:
            if max_steps is not None:
                steps += 1
                if steps > max_steps:
                    self.stuck = True
                    return None
            value = self._step(stop_on_output=True)
            if value is not None or self.waiting or self.halted:
                return value
        return None
