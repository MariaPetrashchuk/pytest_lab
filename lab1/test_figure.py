import unittest
from figure_app import Figure


class TestFigure(unittest.TestCase):

    def test_figure_type(self):
        figure = Figure("квадрат", 5)
        self.assertEqual(figure.get_figure_type(), "квадрат")

    def test_figure_length(self):
        figure = Figure("квадрат", 5)
        self.assertEqual(figure.get_figure_length(), 5)

    def test_angles(self):
        figures = [
            ("квадрат", 4),
            ("прямокутник", 4),
            ("трикутник", 3)
        ]

        for name, angles in figures:
            with self.subTest(name=name):
                figure = Figure(name, 5)
                self.assertEqual(figure.get_angles(), angles)

    def test_zero_length(self):
        with self.assertRaises(AssertionError):
            Figure("квадрат", 0)

    def test_negative_length(self):
        with self.assertRaises(AssertionError):
            Figure("квадрат", -5)

    def test_unknown_type(self):
        with self.assertRaises(AssertionError):
            Figure("коло", 5)

    def test_unknown_type_in_get_angles(self):
        figure = Figure("квадрат", 5)
        figure.figure_type = "коло"

        with self.assertRaises(ValueError):
            figure.get_angles()

    def test_angles_without_assert(self):
        figure = Figure("квадрат", 5)
        figure.get_angles()


if __name__ == "__main__":
    unittest.main()