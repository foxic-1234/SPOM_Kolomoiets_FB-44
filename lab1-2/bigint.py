W = 32
MASK = (1 << W) - 1
HEX_CHARS = "0123456789ABCDEF"
def hex_char_value(c):
    if '0' <= c <= '9':
        return ord(c) - ord('0')
    if 'A' <= c <= 'F':
        return ord(c) - ord('A') + 10
    raise ValueError("bad hex char: " + c)

class BigInt:
    def __init__(self, digits=None):

        if digits is None:
            digits = [0]
        self.digits = list(digits)
        self._normalize()

    def _normalize(self):
        while len(self.digits) > 1 and self.digits[-1] == 0:
            self.digits.pop()

    @staticmethod
    def from_int(n):
        if n < 0 or n > MASK:
            raise ValueError("Integer out of range for BigInt")
        return BigInt([n])
    
    def to_hex(self):
        chars = []

        i = len(self.digits) - 1
        while i >= 0:
            d = self.digits[i]
            k = 7
            while k >= 0:
                nibble = (d >> (k * 4)) & 0xF
                chars.append(HEX_CHARS[nibble])
                k = k - 1
            i = i - 1
        start = 0
        while start < len(chars) - 1 and chars[start] == '0':
            start = start + 1
        
        return ''.join(chars[start:])

    @staticmethod
    def from_hex(s):
        s = s.strip().upper()
        if s.startswith("0X"):
            s = s[2:]
        if s == "":
            raise ValueError("empty string")

        digits = []
        i = len(s)
        while i > 0:
            start = max(0, i - 8)

            d = 0
            j = start
            while j < i:
                d = (d << 4) | hex_char_value(s[j])
                j = j + 1

            digits.append(d)
            i = start
        return BigInt(digits)

    def cmp(self, other):
        if len(self.digits) > len(other.digits):
            return 1
        if len(self.digits) < len(other.digits):
            return -1

        i = len(self.digits) - 1
        while i >= 0:
            if self.digits[i] > other.digits[i]:
                return 1
            if self.digits[i] < other.digits[i]:
                return -1
            i = i - 1

        return 0
    
    def __lt__(self, other):
        return self.cmp(other) < 0
    
    def __le__(self, other):
        return self.cmp(other) <= 0
    
    def __gt__(self, other):
        return self.cmp(other) > 0

    def __ge__(self, other):
        return self.cmp(other) >= 0

    def __eq__(self, other):
        return self.cmp(other) == 0

    def __ne__(self, other):
        return self.cmp(other) != 0

    def add(self, other):
        n = max(len(self.digits), len(other.digits))
        result = []
        carry = 0

        i = 0
        while i < n:
            if i < len(self.digits):
                a = self.digits[i]
            else:
                a = 0
            if i < len(other.digits):
                b = other.digits[i]
            else:
                b = 0

            temp = a + b + carry
            result.append(temp & MASK)
            carry = temp >> W
            i = i + 1

        if carry != 0:
            result.append(carry)

        return BigInt(result)

    def __add__(self, other):
        return self.add(other)

    def sub(self, other):
        if self.cmp(other) < 0:
            raise ValueError("negative result: subtrahend is greater than minuend")

        result = []
        borrow = 0

        i = 0
        while i < len(self.digits):
            a = self.digits[i]
            if i < len(other.digits):
                b = other.digits[i]
            else:
                b = 0

            temp = a - b - borrow
            if temp >= 0:
                result.append(temp)
                borrow = 0
            else:
                result.append(temp + (1 << W))
                borrow = 1
            i = i + 1

        return BigInt(result)

    def __sub__(self, other):
        return self.sub(other)

    def mul(self, other):
        n = len(self.digits)
        m = len(other.digits)
        result = [0] * (n + m)

        j = 0
        while j < m:
            b = other.digits[j]
            if b != 0:
                carry = 0
                i = 0
                while i < n:
                    temp = result[i + j] + self.digits[i] * b + carry
                    result[i + j] = temp & MASK
                    carry = temp >> W
                    i = i + 1
                result[j + n] = carry
            j = j + 1

        return BigInt(result)

    def __mul__(self, other):
        return self.mul(other)

    def square(self):
        a = self.digits
        n = len(a)
        result = [0] * (2 * n)

        i = 0
        while i < n:
            carry = 0
            j = i + 1
            while j < n:
                temp = result[i + j] + a[i] * a[j] + carry
                result[i + j] = temp & MASK
                carry = temp >> W
                j = j + 1
            result[i + n] = carry
            i = i + 1

        carry = 0
        k = 0
        while k < 2 * n:
            temp = (result[k] << 1) | carry
            result[k] = temp & MASK
            carry = temp >> W
            k = k + 1

        carry = 0
        i = 0
        while i < n:
            sq = a[i] * a[i]
            temp = result[2 * i] + (sq & MASK) + carry
            result[2 * i] = temp & MASK
            carry = temp >> W
            temp = result[2 * i + 1] + (sq >> W) + carry
            result[2 * i + 1] = temp & MASK
            carry = temp >> W
            i = i + 1

        return BigInt(result)

    def is_zero(self):
        return len(self.digits) == 1 and self.digits[0] == 0

    def bit_length(self):
        if self.is_zero():
            return 0
        top = self.digits[-1]
        bits = 0
        while top > 0:
            top = top >> 1
            bits = bits + 1
        return (len(self.digits) - 1) * W + bits

    def shift_left(self, k):
        if k < 0:
            raise ValueError("negative shift")
        if self.is_zero():
            return BigInt()
        digit_shift = k // W
        bit_shift = k % W

        result = [0] * digit_shift
        if bit_shift == 0:
            i = 0
            while i < len(self.digits):
                result.append(self.digits[i])
                i = i + 1
        else:
            carry = 0
            i = 0
            while i < len(self.digits):
                d = self.digits[i]
                result.append(((d << bit_shift) & MASK) | carry)
                carry = d >> (W - bit_shift)
                i = i + 1
            result.append(carry)

        return BigInt(result)

    def shift_right(self, k):
        if k < 0:
            raise ValueError("negative shift")
        digit_shift = k // W
        bit_shift = k % W
        n = len(self.digits)
        if digit_shift >= n:
            return BigInt()

        result = []
        i = digit_shift
        while i < n:
            d = self.digits[i] >> bit_shift
            if bit_shift != 0 and i + 1 < n:
                d = d | ((self.digits[i + 1] << (W - bit_shift)) & MASK)
            result.append(d)
            i = i + 1

        return BigInt(result)

    def __lshift__(self, k):
        return self.shift_left(k)

    def __rshift__(self, k):
        return self.shift_right(k)

    def div_mod(self, other):
        if other.is_zero():
            raise ZeroDivisionError("division by zero")
        k = other.bit_length()
        r = self
        q = [0] * len(self.digits)

        while r >= other:
            t = r.bit_length()
            c = other.shift_left(t - k)
            if r < c:
                t = t - 1
                c = other.shift_left(t - k)
            r = r - c
            pos = t - k
            q[pos // W] = q[pos // W] | (1 << (pos % W))

        return BigInt(q), r

    def __floordiv__(self, other):
        return self.div_mod(other)[0]

    def __mod__(self, other):
        return self.div_mod(other)[1]

    def __divmod__(self, other):
        return self.div_mod(other)

    def get_bit(self, i):
        d = i // W
        if d >= len(self.digits):
            return 0
        return (self.digits[d] >> (i % W)) & 1

    def power(self, exp):
        c = BigInt([1])
        i = exp.bit_length() - 1
        while i >= 0:
            if exp.get_bit(i) == 1:
                c = c * self
            if i != 0:
                c = c.square()
            i = i - 1
        return c

    def __pow__(self, exp):
        return self.power(exp)

    def gcd(self, other):
        a = self
        b = other
        while not b.is_zero():
            a, b = b, a % b
        return a

    def lcm(self, other):
        if self.is_zero() or other.is_zero():
            return BigInt()
        return self // self.gcd(other) * other


class Modulus:
    def __init__(self, n):
        if n.is_zero():
            raise ZeroDivisionError("modulus is zero")
        self.n = n
        self.k = len(n.digits)
        self.mu = BigInt([1]).shift_left(2 * self.k * W) // n

    def reduce(self, x):
        if x < self.n:
            return x
        if len(x.digits) > 2 * self.k:
            return x % self.n
        q = x.shift_right((self.k - 1) * W)
        q = q * self.mu
        q = q.shift_right((self.k + 1) * W)
        r = x - q * self.n
        while r >= self.n:
            r = r - self.n
        return r

    def add(self, a, b):
        r = self.reduce(a) + self.reduce(b)
        if r >= self.n:
            r = r - self.n
        return r

    def sub(self, a, b):
        a = self.reduce(a)
        b = self.reduce(b)
        if a >= b:
            return a - b
        return a + self.n - b

    def mul(self, a, b):
        return self.reduce(self.reduce(a) * self.reduce(b))

    def square(self, a):
        return self.reduce(self.reduce(a).square())

    def pow(self, a, d):
        a = self.reduce(a)
        c = self.reduce(BigInt([1]))
        m = d.bit_length()
        i = 0
        while i < m:
            if d.get_bit(i) == 1:
                c = self.reduce(c * a)
            if i != m - 1:
                a = self.reduce(a.square())
            i = i + 1
        return c
