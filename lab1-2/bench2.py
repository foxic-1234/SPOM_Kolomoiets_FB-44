import random
import time

from bigint import BigInt, Modulus, W

BITS = 1024
COUNT = 100
POW_COUNT = 5
CPU_HZ = 3793000000


def random_number(bits):
    digits = []
    i = 0
    while i < bits // W:
        digits.append(random.getrandbits(W))
        i = i + 1
    digits[-1] = digits[-1] | (1 << (W - 1))
    return BigInt(digits)


def measure(name, op, count=COUNT):
    total = 0
    i = 0
    while i < count:
        a = random_number(BITS)
        b = random_number(BITS)
        m = Modulus(random_number(BITS))
        start = time.perf_counter()
        op(a, b, m)
        total = total + time.perf_counter() - start
        i = i + 1
    avg = total / count
    print(f"{name:<22} {avg * 1000000:12.2f} us {avg * CPU_HZ:14.0f} ticks")
    return avg


if __name__ == "__main__":
    print(BITS, "bits,", COUNT, "random runs (A ^ D mod N:", POW_COUNT, "runs)")
    print()
    measure("gcd(A, B)", lambda a, b, m: a.gcd(b))
    measure("lcm(A, B)", lambda a, b, m: a.lcm(b))
    measure("A + B mod N", lambda a, b, m: m.add(a, b))
    measure("A - B mod N", lambda a, b, m: m.sub(a, b))
    measure("A * B mod N", lambda a, b, m: m.mul(a, b))
    measure("A ^ 2 mod N", lambda a, b, m: m.square(a))
    measure("A ^ D mod N", lambda a, b, m: m.pow(a, b), POW_COUNT)
    print()

    print("Barrett reduction vs division")
    t1 = measure("X mod N (Barrett)", lambda a, b, m: m.reduce(a * b))
    t2 = measure("X mod N (div_mod)", lambda a, b, m: (a * b) % m.n)
    print(f"Barrett is {t2 / t1:.2f} times faster")
    print()

    print("Extra task 1: squaring vs multiplication")
    t1 = measure("A * A", lambda a, b, m: a * a)
    t2 = measure("A.square()", lambda a, b, m: a.square())
    print(f"square is {t1 / t2:.2f} times faster")
    t1 = measure("A * A mod N", lambda a, b, m: m.mul(a, a))
    t2 = measure("A ^ 2 mod N", lambda a, b, m: m.square(a))
    print(f"modular square is {t1 / t2:.2f} times faster")
