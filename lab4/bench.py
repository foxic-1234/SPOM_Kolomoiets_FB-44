import random
import time

from onb import M, W, WORDS, TOP_MASK, zero, add, mul, square, trace, power, inverse
from onb import is_zero, from_bits, to_bits

COUNT = 1000
SLOW_COUNT = 20
CPU_HZ = 3793000000


def random_element():
    r = zero()
    i = 0
    while i < WORDS:
        r[i] = random.getrandbits(W)
        i = i + 1
    r[WORDS - 1] = r[WORDS - 1] & TOP_MASK
    return r


def random_nonzero():
    r = random_element()
    while is_zero(r):
        r = random_element()
    return r


def measure(name, op, count):
    total = 0
    i = 0
    while i < count:
        a = random_nonzero()
        b = random_nonzero()
        start = time.perf_counter()
        op(a, b)
        total = total + time.perf_counter() - start
        i = i + 1
    avg = total / count
    print(f"{name:<14} {count:6} {avg * 1000000:14.2f} us {avg * CPU_HZ:16.0f} ticks")
    return avg


def measure_from_bits(count):
    total = 0
    i = 0
    while i < count:
        s = to_bits(random_nonzero())
        start = time.perf_counter()
        from_bits(s)
        total = total + time.perf_counter() - start
        i = i + 1
    avg = total / count
    print(f"{'from_bits':<14} {count:6} {avg * 1000000:14.2f} us {avg * CPU_HZ:16.0f} ticks")
    return avg


if __name__ == "__main__":
    print("GF(2^293), optimal normal basis, average time on random elements")
    print()
    print(f"{'operation':<14} {'runs':>6} {'time':>17} {'CPU ticks':>22}")
    measure("A + B", lambda a, b: add(a, b), COUNT)
    t_mul = measure("A * B", lambda a, b: mul(a, b), COUNT)
    t_square = measure("A ^ 2", lambda a, b: square(a), COUNT)
    measure("Tr(A)", lambda a, b: trace(a), COUNT)
    measure("A ^ E", lambda a, b: power(a, b), SLOW_COUNT)
    measure("A ^ (-1)", lambda a, b: inverse(a), SLOW_COUNT)
    measure("to_bits", lambda a, b: to_bits(a), COUNT)
    measure_from_bits(COUNT)
    print()
    print(f"square is {t_mul / t_square:.0f} times faster than multiplication")
