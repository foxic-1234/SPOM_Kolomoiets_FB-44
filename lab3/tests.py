import random

from gf2m import M, W, WORDS, zero, one, add, mul, square, trace, power, inverse
from gf2m import is_zero, flip_bit, from_bits, to_bits


def random_element():
    r = zero()
    i = 0
    while i < WORDS:
        r[i] = random.getrandbits(W)
        i = i + 1
    r[WORDS - 1] = r[WORDS - 1] & ((1 << (M % W)) - 1)
    return r


def random_nonzero():
    r = random_element()
    while is_zero(r):
        r = random_element()
    return r


def all_ones():
    r = zero()
    i = 0
    while i < M:
        flip_bit(r, i)
        i = i + 1
    return r


def x_power(i):
    r = zero()
    flip_bit(r, i)
    return r


def show(name, x):
    print(f"{name:<16} =", to_bits(x))


def check(name, ok):
    if ok:
        print(f"{name:<40} OK")
    else:
        print(f"{name:<40} FAIL")


if __name__ == "__main__":
    a = random_nonzero()
    b = random_nonzero()
    c = random_nonzero()
    d = random_nonzero()
    e = random_element()
    order = all_ones()

    print("GF(2^293), p(x) = x^293 + x^11 + x^6 + x + 1")
    print()
    show("0", zero())
    show("1", one())
    show("A", a)
    show("B", b)
    show("C", c)
    show("D", d)
    show("E (power)", e)
    print()

    show("A + B", add(a, b))
    show("A * B", mul(a, b))
    show("A ^ 2", square(a))
    show("A ^ E", power(a, e))
    show("A ^ (-1)", inverse(a))
    print(f"{'Tr(A)':<16} =", trace(a))
    print(f"{'Tr(B)':<16} =", trace(b))
    print()

    print("1) (A + B) * C = B * C + C * A")
    left = mul(add(a, b), c)
    right = add(mul(b, c), mul(c, a))
    show("(A + B) * C", left)
    show("B * C + C * A", right)
    check("equal", left == right)
    print()

    print("2) D ^ (2^293 - 1) = 1")
    r = power(d, order)
    show("D ^ (2^293 - 1)", r)
    check("equal 1", r == one())
    print()

    print("3) A * A ^ (-1) = 1")
    r = mul(a, inverse(a))
    show("A * A ^ (-1)", r)
    check("equal 1", r == one())
    print()

    print("4) Other identities")
    check("A + 0 = A", add(a, zero()) == a)
    check("A * 1 = A", mul(a, one()) == a)
    check("A * 0 = 0", is_zero(mul(a, zero())))
    check("A + A = 0", is_zero(add(a, a)))
    check("A * B = B * A", mul(a, b) == mul(b, a))
    check("(A * B) * C = A * (B * C)", mul(mul(a, b), c) == mul(a, mul(b, c)))
    check("A ^ 2 = A * A", square(a) == mul(a, a))
    check("(A + B) ^ 2 = A ^ 2 + B ^ 2", square(add(a, b)) == add(square(a), square(b)))
    check("(A * B) ^ E = A ^ E * B ^ E", power(mul(a, b), e) == mul(power(a, e), power(b, e)))
    check("Tr(A + B) = Tr(A) + Tr(B)", trace(add(a, b)) == trace(a) ^ trace(b))
    check("Tr(A ^ 2) = Tr(A)", trace(square(a)) == trace(a))
    check("Tr(0) = 0, Tr(1) = 1", trace(zero()) == 0 and trace(one()) == 1)
    check("from_bits(to_bits(A)) = A", from_bits(to_bits(a)) == a)
    print()

    print("5) Examples computed by hand")
    r = mul(x_power(292), x_power(1))
    expected = zero()
    flip_bit(expected, 11)
    flip_bit(expected, 6)
    flip_bit(expected, 1)
    flip_bit(expected, 0)
    show("x^292 * x", r)
    check("equal x^11 + x^6 + x + 1", r == expected)

    r = square(x_power(292))
    expected = zero()
    flip_bit(expected, 292)
    flip_bit(expected, 291)
    flip_bit(expected, 20)
    flip_bit(expected, 9)
    flip_bit(expected, 5)
    flip_bit(expected, 4)
    show("(x^292) ^ 2", r)
    check("equal x^292+x^291+x^20+x^9+x^5+x^4", r == expected)
