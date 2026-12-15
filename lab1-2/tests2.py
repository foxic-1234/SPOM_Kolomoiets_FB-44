import random

from bigint import BigInt, Modulus, W


def random_number(bits):
    digits = []
    i = 0
    while i < (bits + W - 1) // W:
        digits.append(random.getrandbits(W))
        i = i + 1
    return BigInt(digits)


def show(name, x):
    print(f"{name:<16} =", x.to_hex())


if __name__ == "__main__":
    one = BigInt.from_int(1)
    two = BigInt.from_int(2)
    three = BigInt.from_int(3)

    a = random_number(1024)
    b = random_number(1024)
    c = random_number(1024)
    n = random_number(1024)
    d = random_number(1024)
    m = Modulus(n)

    show("A", a)
    show("B", b)
    show("C", c)
    show("N (modulus)", n)
    show("D (power)", d)
    print()

    show("gcd(A, B)", a.gcd(b))
    show("lcm(A, B)", a.lcm(b))
    show("A + B mod N", m.add(a, b))
    show("A - B mod N", m.sub(a, b))
    show("A * B mod N", m.mul(a, b))
    show("A ^ 2 mod N", m.square(a))
    show("A ^ D mod N", m.pow(a, d))
    print()

    print("1) (A + B) * C = C * (A + B) = A * C + B * C (mod N)")
    left = m.mul(m.add(a, b), c)
    middle = m.mul(c, m.add(a, b))
    right = m.add(m.mul(a, c), m.mul(b, c))
    show("(A + B) * C", left)
    show("C * (A + B)", middle)
    show("A * C + B * C", right)
    print("equal:", left == middle and middle == right)
    print()

    print("2) K * A = A + A + ... + A (mod N), K >= 100")
    k = BigInt.from_int(random.randint(100, 300))
    s = BigInt()
    i = BigInt()
    while i < k:
        s = m.add(s, a)
        i = i + one
    p = m.mul(k, a)
    show("K", k)
    show("K * A", p)
    show("A + ... + A", s)
    print("equal:", p == s)
    print()

    print("3a) A ^ phi(P) = 1 (mod P), P = 2^1279 - 1 is prime, phi(P) = P - 1")
    prime = one.shift_left(1279) - one
    mp = Modulus(prime)
    x = random_number(1024)
    while x.is_zero():
        x = random_number(1024)
    r = mp.pow(x, prime - one)
    show("A", x)
    show("A ^ (P - 1)", r)
    print("equal 1:", r == one)
    print()

    print("3b) A ^ phi(3^k) = 1 (mod 3^k), phi(3^k) = 2 * 3^(k-1)")
    kk = 646
    n3 = three.power(BigInt.from_int(kk))
    phi = two * three.power(BigInt.from_int(kk - 1))
    m3 = Modulus(n3)
    x = random_number(1024)
    while (x % three).is_zero():
        x = random_number(1024)
    r = m3.pow(x, phi)
    print("k =", kk)
    show("3^k", n3)
    show("A", x)
    show("gcd(A, 3^k)", x.gcd(n3))
    show("A ^ phi(3^k)", r)
    print("equal 1:", r == one)
    print()

    print("4) gcd(A, B) * lcm(A, B) = A * B")
    g = a.gcd(b)
    l = a.lcm(b)
    print("equal:", g * l == a * b)
    print("A mod gcd = 0:", (a % g).is_zero(), " B mod gcd = 0:", (b % g).is_zero())
    print()

    print("5) A ^ 2 = A * A,  A ^ 2 mod N = A * A mod N")
    print("equal:", a.square() == a * a)
    print("equal mod N:", m.square(a) == m.mul(a, a))
