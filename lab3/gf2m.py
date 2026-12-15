M = 293
W = 32
MASK = (1 << W) - 1
WORDS = (M + W - 1) // W


def get_bit(a, i):
    return (a[i // W] >> (i % W)) & 1


def flip_bit(a, i):
    a[i // W] = a[i // W] ^ (1 << (i % W))


def zero():
    return [0] * WORDS


def one():
    r = [0] * WORDS
    r[0] = 1
    return r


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
            flip_bit(r, M - 1 - i)
        elif s[i] != "0":
            raise ValueError("bit string must contain only 0 and 1")
        i = i + 1
    return r


def to_bits(a):
    s = ""
    i = M - 1
    while i >= 0:
        if get_bit(a, i) == 1:
            s = s + "1"
        else:
            s = s + "0"
        i = i - 1
    return s


def reduce(c):
    t = [0] * (2 * WORDS)
    i = 0
    while i < 2 * WORDS:
        t[i] = c[i]
        i = i + 1
    i = 2 * M - 2
    while i >= M:
        if get_bit(t, i) == 1:
            flip_bit(t, i)
            flip_bit(t, i - M + 11)
            flip_bit(t, i - M + 6)
            flip_bit(t, i - M + 1)
            flip_bit(t, i - M)
        i = i - 1
    r = [0] * WORDS
    i = 0
    while i < WORDS:
        r[i] = t[i]
        i = i + 1
    return r


def mul(a, b):
    c = [0] * (2 * WORDS)
    i = 0
    while i < M:
        if get_bit(b, i) == 1:
            k = i // W
            s = i % W
            j = 0
            while j < WORDS:
                t = a[j] << s
                c[j + k] = c[j + k] ^ (t & MASK)
                c[j + k + 1] = c[j + k + 1] ^ (t >> W)
                j = j + 1
        i = i + 1
    return reduce(c)


def square(a):
    c = [0] * (2 * WORDS)
    i = 0
    while i < M:
        if get_bit(a, i) == 1:
            flip_bit(c, 2 * i)
        i = i + 1
    return reduce(c)


def trace(a):
    t = a
    r = a
    i = 1
    while i < M:
        t = square(t)
        r = add(r, t)
        i = i + 1
    return get_bit(r, 0)


def power(a, e):
    r = one()
    i = M - 1
    while i >= 0:
        r = square(r)
        if get_bit(e, i) == 1:
            r = mul(r, a)
        i = i - 1
    return r


def is_zero(a):
    i = 0
    while i < WORDS:
        if a[i] != 0:
            return False
        i = i + 1
    return True


def inverse(a):
    if is_zero(a):
        raise ZeroDivisionError("zero has no inverse")
    t = a
    r = one()
    i = 1
    while i < M:
        t = square(t)
        r = mul(r, t)
        i = i + 1
    return r
