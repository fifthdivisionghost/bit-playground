import unittest

import bits


class BitTests(unittest.TestCase):
    def test_matches_the_built_ins(self):
        for n in range(300):
            self.assertEqual(bits.to_base(n, 2), format(n, "b"))
            self.assertEqual(bits.to_base(n, 16), format(n, "x"))
            for base in range(2, 17):
                self.assertEqual(bits.from_base(bits.to_base(n, base), base), n)

    def test_rejects_bad_input(self):
        for text, base in (("102", 2), ("g", 16), ("", 10), ("-5", 10), ("1", 1), ("1", 17)):
            with self.subTest(text=text, base=base), self.assertRaises(ValueError):
                bits.from_base(text, base)
        with self.assertRaises(ValueError):
            bits.to_base(-1, 2)
        with self.assertRaises(ValueError):
            bits.to_base(1, 17)

    def test_single_bits(self):
        self.assertEqual(bits.get_bit(0b1010, 1), 1)
        self.assertEqual(bits.get_bit(0b1010, 0), 0)
        self.assertEqual(bits.set_bit(0b1010, 0), 0b1011)
        self.assertEqual(bits.clear_bit(0b1010, 1), 0b1000)
        self.assertEqual(bits.toggle_bit(0b1010, 3), 0b0010)

    def test_truth_table(self):
        self.assertEqual(bits.truth_table(12, 10, 4)[2:],
                         ["a & b  1000     8", "a | b  1110    14", "a ^ b  0110     6"])

    def test_float_demo(self):
        total, equal, close = bits.float_demo()
        self.assertNotEqual(total, 0.3)
        self.assertFalse(equal)
        self.assertTrue(close)


if __name__ == "__main__":
    unittest.main()
