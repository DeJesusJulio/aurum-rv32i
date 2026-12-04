def to_unsigned(x, num_bits):
    # turn any int (including negatives) into its num_bits two's complement pattern
    return x % (2 ** num_bits)


def to_signed(x, num_bits):
    # read bits as two's complement: if the MSB is 1, the value is negative
    x = to_unsigned(x, num_bits)
    if x >= 2 ** (num_bits - 1):
        x -= 2 ** num_bits
    return x


def to_bin(n, num_bits):
    # convert decimal to binary (negatives come out as two's complement)
    n = to_unsigned(n, num_bits)
    bits = ""
    for _ in range(num_bits):
        bits = str(n % 2) + bits
        n //= 2
    return bits


def to_hex(n, num_bits):
    # convert decimal to hexadecimal
    n = to_unsigned(n, num_bits)
    digits = "0123456789ABCDEF"
    hex_str = ""
    for _ in range(num_bits // 4):
        hex_str = digits[n % 16] + hex_str
        n //= 16
    return hex_str


def from_bin(s):
    # turn a binary string back into a decimal number
    result = 0
    for c in s:
        result = result * 2 + int(c)
    return result


def add(a, b, num_bits):
    # add, drop the extra carry, and report signed overflow
    result = to_unsigned(a + b, num_bits)
    true_sum = to_signed(a, num_bits) + to_signed(b, num_bits)
    overflow = true_sum != to_signed(result, num_bits)
    return result, overflow

