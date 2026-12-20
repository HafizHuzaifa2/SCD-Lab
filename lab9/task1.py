import unittest

def to_celsius(f):
    if not isinstance(f, (int, float)):
        raise TypeError("Input must be a number")

    return (f - 32) * 5 / 9


def to_fahrenheit(c):
    if not isinstance(c, (int, float)):
        raise TypeError("Input must be a number")

    return (c * 9 / 5) + 32


class TestTemperatureConversion(unittest.TestCase):

    # to_celsius() corner cases

    def test_absolute_zero_fahrenheit(self):
        self.assertAlmostEqual(to_celsius(-459.67), -273.15, places=2)

    def test_negative_fahrenheit(self):
        self.assertAlmostEqual(to_celsius(-40), -40)

    def test_extreme_fahrenheit(self):
        self.assertAlmostEqual(to_celsius(1000000), 555537.78, delta=0.01)

    # to_fahrenheit() corner cases

    def test_absolute_zero_celsius(self):
        self.assertAlmostEqual(to_fahrenheit(-273.15), -459.67, places=2)

    def test_negative_celsius(self):
        self.assertAlmostEqual(to_fahrenheit(-40), -40)

    def test_extreme_celsius(self):
        self.assertAlmostEqual(to_fahrenheit(1000000), 1800032)

    # Invalid inputs for to_celsius()

    def test_invalid_input_celsius(self):
        invalid_values = ["abc", None, [], {}]

        for value in invalid_values:
            with self.subTest(value=value):
                with self.assertRaises((TypeError, ValueError)):
                    to_celsius(value)

    # Invalid inputs for to_fahrenheit()

    def test_invalid_input_fahrenheit(self):
        invalid_values = ["abc", None, [], {}]

        for value in invalid_values:
            with self.subTest(value=value):
                with self.assertRaises((TypeError, ValueError)):
                    to_fahrenheit(value)


if __name__ == "__main__":
    unittest.main()
