"""Base conversion and bit tricks, written without bin(), hex() or int(x, base)."""

DIGITS = "0123456789abcdef"


def to_base(n, base):
    """Write a non-negative whole number in any base from 2 to 16."""
    if not 2 <= base <= 16:
        raise ValueError("base must be from 2 to 16")
    if n < 0:
        raise ValueError("number must not be negative")
    if n == 0:
        return "0"
    result = ""
    while n > 0:
        result = DIGITS[n % base] + result
        n //= base
    return result


def from_base(text, base):
    if not 2 <= base <= 16:
        raise ValueError("base must be from 2 to 16")
    text = text.strip().lower()
    if not text:
        raise ValueError("nothing to convert")
    value = 0
    for character in text:
        digit = DIGITS.find(character)
        if digit == -1 or digit >= base:
            raise ValueError(f"{character!r} is not a base {base} digit")
        value = value * base + digit
    return value


def get_bit(n, position):
    return (n >> position) & 1


def set_bit(n, position):
    return n | (1 << position)


def clear_bit(n, position):
    return n & ~(1 << position)


def toggle_bit(n, position):
    return n ^ (1 << position)


def truth_table(a, b, width=8):
    """Bitwise AND, OR and XOR of a and b as aligned rows."""
    rows = [("a", a), ("b", b), ("a & b", a & b), ("a | b", a | b), ("a ^ b", a ^ b)]
    return [f"{name:<6} {to_base(value, 2):0>{width}} {value:>5}" for name, value in rows]


def float_demo():
    total = 0.1 + 0.2
    return total, total == 0.3, abs(total - 0.3) < 1e-9
