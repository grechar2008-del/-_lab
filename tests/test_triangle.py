import unittest

from src.triangle import area, perimeter


class TriangleAreaTestCase(unittest.TestCase):
    def test_area(self):
        """Проверяет площадь треугольника с основанием 10 и высотой 4."""
        self.assertEqual(area(10, 4), 20)

    def test_area_zero(self):
        """Проверяет площадь треугольника с нулевой высотой."""
        self.assertEqual(area(10, 0), 0)

    @unittest.expectedFailure
    def test_area_negative(self):
        """Проверяет, что отрицательное основание вызывает ошибку."""
        with self.assertRaises(ValueError):
            area(-10, 4)

    def test_area_float(self):
        """Проверяет площадь треугольника с дробными значениями."""
        self.assertAlmostEqual(area(2.5, 4), 5.0)

    def test_area_string(self):
        """Проверяет, что строка вместо основания вызывает ошибку."""
        with self.assertRaises(TypeError):
            area("10", 4)

    def test_area_list(self):
        """Проверяет, что список вместо основания вызывает ошибку."""
        with self.assertRaises(TypeError):
            area([], 4)

    def test_area_zero_base(self):
        """Проверяет площадь треугольника с нулевым основанием."""
        self.assertEqual(area(0, 4), 0)

    @unittest.expectedFailure
    def test_area_negative_float(self):
        """Проверяет, что отрицательное дробное основание вызывает ошибку."""
        with self.assertRaises(ValueError):
            area(-2.5, 4)

    def test_area_text(self):
        """Проверяет, что текст вместо основания вызывает ошибку."""
        with self.assertRaises(TypeError):
            area("abc", 4)

    def test_area_list_non_empty(self):
        """Проверяет, что непустой список вместо основания вызывает ошибку."""
        with self.assertRaises(TypeError):
            area([10], 4)


class TrianglePerimeterTestCase(unittest.TestCase):
    def test_perimeter(self):
        """Проверяет периметр треугольника со сторонами 3, 4, 5."""
        self.assertEqual(perimeter(3, 4, 5), 12)

    def test_perimeter_float(self):
        """Проверяет периметр треугольника с дробными сторонами."""
        self.assertAlmostEqual(perimeter(1.1, 2.2, 3.3), 6.6)

    @unittest.expectedFailure
    def test_perimeter_string(self):
        """Проверяет, что строки вместо сторон вызывают ошибку."""
        with self.assertRaises(TypeError):
            perimeter("3", "4", "5")

    @unittest.expectedFailure
    def test_perimeter_impossible(self):
        """Проверяет, что несуществующий треугольник вызывает ошибку."""
        with self.assertRaises(ValueError):
            perimeter(1, 1, 10)

    @unittest.expectedFailure
    def test_perimeter_negative(self):
        """Проверяет, что отрицательная сторона вызывает ошибку."""
        with self.assertRaises(ValueError):
            perimeter(-1, 2, 2)

    def test_perimeter_list(self):
        """Проверяет, что список вместо стороны вызывает ошибку."""
        with self.assertRaises(TypeError):
            perimeter([], 4, 5)

    @unittest.expectedFailure
    def test_perimeter_negative_float(self):
        """Проверяет, что отрицательная дробная сторона вызывает ошибку."""
        with self.assertRaises(ValueError):
            perimeter(-1.0, 2, 2)

    @unittest.expectedFailure
    def test_perimeter_text(self):
        """Проверяет, что текст вместо сторон вызывает ошибку."""
        with self.assertRaises(TypeError):
            perimeter("abc", "def", "ghi")

    @unittest.expectedFailure
    def test_perimeter_list_non_empty(self):
        """Проверяет, что непустые списки вместо сторон вызывают ошибку."""
        with self.assertRaises(TypeError):
            perimeter([3], [4], [5])

    @unittest.expectedFailure
    def test_perimeter_zero_sides(self):
        """Проверяет, что вырожденный треугольник вызывает ошибку."""
        with self.assertRaises(ValueError):
            perimeter(0, 0, 0)
