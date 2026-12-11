import unittest

from src.square import area, perimeter


class SquareAreaTestCase(unittest.TestCase):
    def test_area(self):
        """Проверяет площадь квадрата со стороной 5."""
        self.assertEqual(area(5), 25)

    def test_area_zero(self):
        """Проверяет площадь квадрата с нулевой стороной."""
        self.assertEqual(area(0), 0)

    def test_area_float(self):
        """Проверяет площадь квадрата с дробной стороной."""
        self.assertAlmostEqual(area(1.5), 2.25)

    def test_area_string(self):
        """Проверяет, что строка вместо стороны вызывает ошибку."""
        with self.assertRaises(TypeError):
            area("5")

    @unittest.expectedFailure
    def test_area_negative(self):
        """Проверяет, что отрицательная сторона вызывает ошибку."""
        with self.assertRaises(ValueError):
            area(-5)

    def test_area_list(self):
        """Проверяет, что список вместо стороны вызывает ошибку."""
        with self.assertRaises(TypeError):
            area([])

    def test_area_zero_float(self):
        """Проверяет площадь квадрата с нулевой дробной стороной."""
        self.assertEqual(area(0.0), 0.0)

    @unittest.expectedFailure
    def test_area_negative_float(self):
        """Проверяет, что отрицательная дробная сторона вызывает ошибку."""
        with self.assertRaises(ValueError):
            area(-1.5)

    def test_area_text(self):
        """Проверяет, что текст вместо стороны вызывает ошибку."""
        with self.assertRaises(TypeError):
            area("abc")

    def test_area_list_non_empty(self):
        """Проверяет, что непустой список вместо стороны вызывает ошибку."""
        with self.assertRaises(TypeError):
            area([2])


class SquarePerimeterTestCase(unittest.TestCase):
    def test_perimeter(self):
        """Проверяет периметр квадрата со стороной 5."""
        self.assertEqual(perimeter(5), 20)

    def test_perimeter_zero(self):
        """Проверяет периметр квадрата с нулевой стороной."""
        self.assertEqual(perimeter(0), 0)

    def test_perimeter_float(self):
        """Проверяет периметр квадрата с дробной стороной."""
        self.assertAlmostEqual(perimeter(1.5), 6.0)

    @unittest.expectedFailure
    def test_perimeter_string(self):
        """Проверяет, что строка вместо стороны вызывает ошибку."""
        with self.assertRaises(TypeError):
            perimeter("5")

    @unittest.expectedFailure
    def test_perimeter_negative(self):
        """Проверяет, что отрицательная сторона вызывает ошибку."""
        with self.assertRaises(ValueError):
            perimeter(-3)

    @unittest.expectedFailure
    def test_perimeter_list(self):
        """Проверяет, что список вместо стороны вызывает ошибку."""
        with self.assertRaises(TypeError):
            perimeter([])

    def test_perimeter_zero_float(self):
        """Проверяет периметр квадрата с нулевой дробной стороной."""
        self.assertEqual(perimeter(0.0), 0.0)

    @unittest.expectedFailure
    def test_perimeter_negative_float(self):
        """Проверяет, что отрицательная дробная сторона вызывает ошибку."""
        with self.assertRaises(ValueError):
            perimeter(-1.5)

    @unittest.expectedFailure
    def test_perimeter_text(self):
        """Проверяет, что текст вместо стороны вызывает ошибку."""
        with self.assertRaises(TypeError):
            perimeter("abc")

    @unittest.expectedFailure
    def test_perimeter_list_non_empty(self):
        """Проверяет, что непустой список вместо стороны вызывает ошибку."""
        with self.assertRaises(TypeError):
            perimeter([2])
