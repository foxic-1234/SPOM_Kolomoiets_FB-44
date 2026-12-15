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
