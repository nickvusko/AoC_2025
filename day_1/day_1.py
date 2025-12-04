from pathlib import Path
from helper import parse_input

INPUT = parse_input(Path("input.txt"))
START = 50


def do_tick(start: int, ticks: int, plus: bool = False) -> int:
    """Tick."""
    delta = ticks if plus else -ticks
    return (start + delta) % 100


def hits(start: int, ticks: int, plus: bool = False) -> int:
    """Tick."""
    if ticks <= 0:
        return 0
    dir_val = 1 if plus else -1

    k0 = (-dir_val * start) % 100
    if k0 == 0:
        k0 = 100
    return 0 if ticks < k0 else 1 + (ticks - k0) // 100


def day_1_1(input_file: list) -> int:
    """Process first task."""
    position = START
    pswd = 0
    for tick in input_file:
        position = do_tick(position, int(tick[1:]), plus=True if tick[0] == "R" else False)
        if position == 0:
            pswd += 1
    return pswd


def day_1_2(input_file: list) -> int:
    """Process second task."""
    position = START
    pswd = 0
    for tick in input_file:
        pswd += hits(position, int(tick[1:]), plus=True if tick[0] == "R" else False)
        position = do_tick(position, int(tick[1:]), plus=True if tick[0] == "R" else False)
    return pswd


# print(day_1_1(INPUT))
# print(day_1_2(INPUT))