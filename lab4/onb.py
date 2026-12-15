M = 293
P = 2 * M + 1
W = 32
MASK = (1 << W) - 1
WORDS = (M + W - 1) // W
TOP_MASK = (1 << (M % W)) - 1


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i = i + 1
    return True


def order_of_two(p):
    k = 1
    t = 2 % p
    while t != 1:
        t = (t * 2) % p
        k = k + 1
    return k


def onb_exists(m):
    p = 2 * m + 1
    if not is_prime(p):
        return False
    k = order_of_two(p)
    if k == 2 * m:
        return True
    if p % 4 == 3 and k == m:
        return True
    return False


def build_lambda():
    powers = [0] * M
    t = 1
    i = 0
    while i < M:
        powers[i] = t
        t = (t * 2) % P
        i = i + 1
    i = 0
    while i < M:
        j = 0
        while j < M:
            a = powers[i]
            b = powers[j]
            if (a + b) % P == 1 or (a - b) % P == 1 or (b - a) % P == 1 or (-a - b) % P == 1:
                if FIRST[i] == -1:
                    FIRST[i] = j
                else:
                    SECOND[i] = j
            j = j + 1
        i = i + 1


FIRST = [-1] * M
SECOND = [-1] * M
build_lambda()


def get_bit(a, i):
    return (a[i // W] >> (i % W)) & 1


def flip_bit(a, i):
    a[i // W] = a[i // W] ^ (1 << (i % W))


def zero():
    return [0] * WORDS


def one():
    r = [0] * WORDS
    i = 0
    while i < WORDS:
        r[i] = MASK
        i = i + 1
    r[WORDS - 1] = TOP_MASK
    return r


def is_zero(a):
    i = 0
    while i < WORDS:
        if a[i] != 0:
            return False
        i = i + 1
    return True


def add(a, b):
    r = [0] * WORDS
    i = 0
    while i < WORDS:
        r[i] = a[i] ^ b[i]
        i = i + 1
    return r


def from_bits(s):
    if len(s) != M:
        raise ValueError("bit string must have exactly M bits")
    r = [0] * WORDS
    i = 0
    while i < M:
        if s[i] == "1":
            flip_bit(r, i)
        elif s[i] != "0":
            raise ValueError("bit string must contain only 0 and 1")
        i = i + 1
    return r


def to_bits(a):
    s = ""
    i = 0
    while i < M:
        if get_bit(a, i) == 1:
            s = s + "1"
        else:
            s = s + "0"
        i = i + 1
    return s


def square(a):
    r = [0] * WORDS
    carry = get_bit(a, M - 1)
    i = 0
    while i < WORDS:
        r[i] = ((a[i] << 1) & MASK) | carry
        carry = a[i] >> (W - 1)
        i = i + 1
    r[WORDS - 1] = r[WORDS - 1] & TOP_MASK
    return r


def trace(a):
    c = 0
    i = 0
    while i < M:
        c = c ^ get_bit(a, i)
        i = i + 1
    return c


def rotate_left(a):
    r = [0] * WORDS
    i = 0
    while i < WORDS:
        r[i] = a[i] >> 1
        if i + 1 < WORDS:
            r[i] = r[i] | ((a[i + 1] & 1) << (W - 1))
        i = i + 1
    if get_bit(a, 0) == 1:
        flip_bit(r, M - 1)
    return r


def mul(u, v):
    shifts = [0] * M
    i = 0
    while i < M:
        shifts[i] = v
        v = rotate_left(v)
        i = i + 1
    z = [0] * WORDS
    i = 0
    while i < M:
        t = shifts[FIRST[i]]
        if SECOND[i] != -1:
            t = add(t, shifts[SECOND[i]])
        j = 0
        while j < WORDS:
            z[j] = z[j] ^ (u[j] & t[j])
            j = j + 1
        u = rotate_left(u)
        i = i + 1
    return z


def power(a, e):
    r = one()
    i = M - 1
    while i >= 0:
        r = square(r)
        if get_bit(e, i) == 1:
            r = mul(r, a)
        i = i - 1
    return r


def inverse(a):
    if is_zero(a):
        raise ZeroDivisionError("zero has no inverse")
    n = M - 1
    i = 0
    while (n >> i) > 1:
        i = i + 1
    b = a
    k = 1
    i = i - 1
    while i >= 0:
        t = b
        j = 0
        while j < k:
            t = square(t)
            j = j + 1
        b = mul(b, t)
        k = 2 * k
        if (n >> i) & 1 == 1:
            b = mul(square(b), a)
            k = k + 1
        i = i - 1
    return square(b)
