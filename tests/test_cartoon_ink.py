import unittest
from painter.cartoon import make_face


class CartoonInkTests(unittest.TestCase):
    def test_all_expressions_are_transparent_and_distinct(self):
        faces = [make_face(name) for name in
                 ("smile", "talk", "mad", "shock", "panic", "dead")]
        for face in faces:
            self.assertEqual(face.size, (876, 574))
            self.assertEqual(face.mode, "RGBA")
            self.assertIsNotNone(face.getbbox())
            self.assertEqual(face.getpixel((0, 0))[3], 0)
        self.assertEqual(len({face.tobytes() for face in faces}), 6)

    def test_unknown_expression(self):
        with self.assertRaises(ValueError):
            make_face("unknown")


if __name__ == "__main__":
    unittest.main()
