import random
import time

from bigint import BigInt, W

BITS = 1024
COUNT = 100
CPU_HZ = 3793000000


def random_number(bits):
    digits = []
    i = 0
    while i < bits // W:
        digits.append(random.getrandbits(W))
        i = i + 1
    digits[-1] = digits[-1] | (1 << (W - 1))
    return BigInt(digits)


def measure(name, op):
    total = 0
    i = 0
    while i < COUNT:
        a = random_number(BITS)
        b = random_number(BITS)
        c = random_number(BITS // 2)
        if a < b:
            a, b = b, a
        start = time.perf_counter()
        op(a, b, c)
        total = total + time.perf_counter() - start
        i = i + 1
    avg = total / COUNT
    print(f"{name:<10} {avg * 1000000:12.2f} us {avg * CPU_HZ:14.0f} ticks")


if __name__ == "__main__":
    n = BigInt.from_int(16)
    print(BITS, "bits,", COUNT, "random runs")
    print()
    measure("A + B", lambda a, b, c: a + b)
    measure("A - B", lambda a, b, c: a - b)
    measure("A * B", lambda a, b, c: a * b)
    measure("A ^ 2", lambda a, b, c: a.square())
    measure("A / C", lambda a, b, c: a // c)
    measure("A mod C", lambda a, b, c: a % c)
    measure("A ^ 16", lambda a, b, c: a.power(n))
