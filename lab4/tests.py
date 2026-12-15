import random

from onb import M, P, W, WORDS, TOP_MASK, FIRST, SECOND
from onb import is_prime, order_of_two, onb_exists
from onb import zero, one, add, mul, square, trace, power, inverse
from onb import is_zero, get_bit, flip_bit, from_bits, to_bits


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


def basis(i):
    r = zero()
    flip_bit(r, i)
    return r


def lambda_ones():
    count = 0
    i = 0
    while i < M:
        if FIRST[i] != -1:
            count = count + 1
        if SECOND[i] != -1:
            count = count + 1
        i = i + 1
    return count


def mul_by_formula(u, v):
    z = zero()
    i = 0
    while i < M:
        c = 0
        j = 0
        while j < M:
            if get_bit(u, (i + j) % M) == 1:
                c = c ^ get_bit(v, (i + FIRST[j]) % M)
                if SECOND[j] != -1:
                    c = c ^ get_bit(v, (i + SECOND[j]) % M)
            j = j + 1
        if c == 1:
            flip_bit(z, i)
        i = i + 1
    return z


def number_to_bits(e):
    s = ""
    i = M - 1
    while i >= 0:
        if get_bit(e, i) == 1:
            s = s + "1"
        else:
            s = s + "0"
        i = i - 1
    return s


def show(name, x):
    print(f"{name:<16} =", to_bits(x))


def check(name, ok):
    if ok:
        print(f"{name:<40} OK")
    else:
        print(f"{name:<40} FAIL")


if __name__ == "__main__":
    print("0) Optimal normal basis of type 2")
    print("m =", M)
    print("p = 2m + 1 =", P)
    print("p is prime:", is_prime(P))
    print("p mod 4 =", P % 4)
    print("order of 2 mod p: k =", order_of_two(P), " 2m =", 2 * M)
    check("ONB exists", onb_exists(M))
    print("ones in matrix:", lambda_ones(), " 2m - 1 =", 2 * M - 1)
    check("matrix is optimal", lambda_ones() == 2 * M - 1)
    print()

    a = random_nonzero()
    b = random_nonzero()
    c = random_nonzero()
    d = random_nonzero()
    e = random_element()
    order = one()

    show("0", zero())
    show("1", one())
    show("A", a)
    show("B", b)
    show("C", c)
    show("D", d)
    print(f"{'E (power)':<16} =", number_to_bits(e))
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

    print("5) Multiplication by the formula z_i = (u <<< i) * L * (v <<< i)^T")
    r = mul_by_formula(a, b)
    show("A * B", r)
    check("equal", r == mul(a, b))
    print()

    print("6) Square of the last basis element is the first one")
    r = mul(basis(M - 1), basis(M - 1))
    show("x^(2^292) ^ 2", r)
    check("equal x", r == basis(0))
