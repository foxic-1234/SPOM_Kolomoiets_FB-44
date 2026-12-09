import random

from bigint import BigInt, W


def random_number(bits):
    digits = []
    i = 0
    while i < (bits + W - 1) // W:
        digits.append(random.getrandbits(W))
        i = i + 1
    return BigInt(digits)


def read_number(prompt):
    while True:
        s = input(prompt)
        try:
            return BigInt.from_hex(s)
        except ValueError as e:
            print("error:", e)


if __name__ == "__main__":
    a = random_number(1024)
    b = random_number(1024)
    c = random_number(1024)
    if a < b:
        a, b = b, a
    n = BigInt.from_int(random.randint(2, 16))
    m = BigInt.from_int(random.randint(100, 300))

    print("A =", a.to_hex())
    print("B =", b.to_hex())
    print("C =", c.to_hex())
    print("N =", n.to_hex())
    print("M =", m.to_hex())
    print()

    print("A + B   =", (a + b).to_hex())

    if a >= b:
        print("A - B   =", (a - b).to_hex())
    else:
        print("A - B   = error: A < B")

    print("A * B   =", (a * b).to_hex())
    print("A ^ 2   =", a.square().to_hex())

    if b.is_zero():
        print("A / B   = error: B = 0")
        print("A mod B = error: B = 0")
    else:
        q, r = a.div_mod(b)
        print("A / B   =", q.to_hex())
        print("A mod B =", r.to_hex())

    print("A ^ N   =", a.power(n).to_hex())
    print()

    left = (a + b) * c
    middle = c * (a + b)
    right = a * c + b * c
    print("(A + B) * C   =", left.to_hex())
    print("C * (A + B)   =", middle.to_hex())
    print("A * C + B * C =", right.to_hex())
    print("equal:", left == middle and middle == right)
    print()

    one = BigInt.from_int(1)
    s = BigInt()
    i = BigInt()
    while i < m:
        s = s + a
        i = i + one
    p = m * a
    print("M * A           =", p.to_hex())
    print("A + A + ... + A =", s.to_hex())
    print("equal:", p == s)
