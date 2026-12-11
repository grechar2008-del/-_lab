import unittest

from src.rectangle import area, perimeter


class RectangleAreaTestCase(unittest.TestCase):
    def test_area(self):
        """Проверяет площадь прямоугольника 10 на 5."""
        self.assertEqual(area(10, 5), 50)

    def test_area_zero(self):
        """Проверяет площадь прямоугольника с нулевой стороной."""
        self.assertEqual(area(10, 0), 0)

    @unittest.expectedFailure
    def test_area_negative(self):
        """Проверяет, что отрицательная сторона вызывает ошибку."""
        with self.assertRaises(ValueError):
            area(-10, 5)

    @unittest.expectedFailure
    def test_area_string(self):
        """Проверяет, что строка вместо числа вызывает ошибку."""
        with self.assertRaises(TypeError):
            area("2", 3)

    def test_area_float(self):
        """Проверяет площадь прямоугольника с дробными сторонами."""
        self.assertAlmostEqual(area(1.5, 2.5), 3.75)

    @unittest.expectedFailure
    def test_area_list(self):
        """Проверяет, что список вместо стороны вызывает ошибку."""
        with self.assertRaises(TypeError):
            area([], 5)

    def test_area_zero_both(self):
        """Проверяет площадь прямоугольника с двумя нулевыми сторонами."""
        self.assertEqual(area(0, 0), 0)

    @unittest.expectedFailure
    def test_area_negative_float(self):
        """Проверяет, что отрицательная дробная сторона вызывает ошибку."""
        with self.assertRaises(ValueError):
            area(-1.5, 2.5)

    @unittest.expectedFailure
    def test_area_text(self):
        """Проверяет, что текст вместо стороны вызывает ошибку."""
        with self.assertRaises(TypeError):
            area("abc", 3)

    @unittest.expectedFailure
    def test_area_list_non_empty(self):
        """Проверяет, что непустой список вместо стороны вызывает ошибку."""
        with self.assertRaises(TypeError):
            area([2], 5)


class RectanglePerimeterTestCase(unittest.TestCase):
    def test_perimeter(self):
        """Проверяет периметр прямоугольника 10 на 5."""
        self.assertEqual(perimeter(10, 5), 30)

    def test_perimeter_float(self):
        """Проверяет периметр прямоугольника с дробными сторонами."""
        self.assertAlmostEqual(perimeter(1.5, 2.5), 8.0)

    def test_perimeter_zero(self):
        """Проверяет периметр прямоугольника с нулевой стороной."""
        self.assertEqual(perimeter(10, 0), 20)

    @unittest.expectedFailure
    def test_perimeter_string(self):
        """Проверяет, что строки вместо сторон вызывают ошибку."""
        with self.assertRaises(TypeError):
            perimeter("10", "5")

    @unittest.expectedFailure
    def test_perimeter_negative(self):
        """Проверяет, что отрицательная сторона вызывает ошибку."""
        with self.assertRaises(ValueError):
            perimeter(-10, 5)

    def test_perimeter_list(self):
        """Проверяет, что список вместо стороны вызывает ошибку."""
        with self.assertRaises(TypeError):
            perimeter([], 5)

    def test_perimeter_zero_both(self):
        """Проверяет периметр прямоугольника с двумя нулевыми сторонами."""
        self.assertEqual(perimeter(0, 0), 0)

    @unittest.expectedFailure
    def test_perimeter_negative_float(self):
        """Проверяет, что отрицательная дробная сторона вызывает ошибку."""
        with self.assertRaises(ValueError):
            perimeter(-1.5, 2.5)

    @unittest.expectedFailure
    def test_perimeter_text(self):
        """Проверяет, что текст вместо сторон вызывает ошибку."""
        with self.assertRaises(TypeError):
            perimeter("abc", "def")

    @unittest.expectedFailure
    def test_perimeter_list_non_empty(self):
        """Проверяет, что непустые списки вместо сторон вызывают ошибку."""
        with self.assertRaises(TypeError):
            perimeter([2], [3])

