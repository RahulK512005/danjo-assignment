from django.test import SimpleTestCase

from assignment.rectangle import Rectangle


class RectangleTest(SimpleTestCase):
    def test_initialization_and_dictionary_output(self) -> None:
        rectangle = Rectangle(10, 5)
        self.assertEqual(rectangle.length, 10)
        self.assertEqual(rectangle.width, 5)
        self.assertEqual(list(rectangle), [{"length": 10}, {"width": 5}])

    def test_repeated_iteration(self) -> None:
        rectangle = Rectangle(7, 3)
        self.assertEqual(list(rectangle), [{"length": 7}, {"width": 3}])
        self.assertEqual(list(rectangle), [{"length": 7}, {"width": 3}])

    def test_invalid_length_type(self) -> None:
        with self.assertRaisesRegex(TypeError, "length must be an integer"):
            Rectangle("10", 5)

    def test_invalid_width_type(self) -> None:
        with self.assertRaisesRegex(TypeError, "width must be an integer"):
            Rectangle(10, 5.0)

    def test_boolean_is_rejected(self) -> None:
        with self.assertRaisesRegex(TypeError, "length must be an integer"):
            Rectangle(True, 5)
