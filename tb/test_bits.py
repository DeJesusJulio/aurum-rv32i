from bits import to_bin, to_hex, from_bin, to_signed, to_unsigned, add


def test_to_bin():
    assert to_bin(5, 4) == "0101"
    assert to_bin(22, 5) == "10110"
    assert to_bin(-5, 4) == "1011"


def test_to_hex():
    assert to_hex(749, 12) == "2ED"
    assert to_hex(255, 8) == "FF"


def test_from_bin():
    assert from_bin("10110") == 22
    assert from_bin("1111") == 15


def test_to_signed():
    assert to_signed(0b1011, 4) == -5
    assert to_signed(0b0111, 4) == 7


def test_to_unsigned():
    assert to_unsigned(-5, 4) == 11


def test_add():
    assert add(5, -5, 4) == (0, False)
    assert add(7, 1, 4) == (8, True)
    assert add(3, 2, 4) == (5, False)

if __name__ == "__main__":
    test_to_bin()
    test_to_hex()
    test_from_bin()
    test_to_signed()
    test_to_unsigned()
    test_add()
    print("All tests passed!")    