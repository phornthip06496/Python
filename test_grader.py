import unittest

from grader import check_result, get_grade, validate_score


class TestGrader(unittest.TestCase):
    def test_grade_boundaries(self):
        self.assertEqual(get_grade(80)[0], "A")
        self.assertEqual(get_grade(79.9)[0], "B+")
        self.assertEqual(get_grade(50)[0], "D")
        self.assertEqual(get_grade(49.9)[0], "F")

    def test_pass_fail(self):
        self.assertTrue(check_result("a", 50).passed)
        self.assertFalse(check_result("b", 49).passed)
        self.assertTrue(check_result("c", 55, pass_score=55).passed)

    def test_invalid(self):
        for bad in ("abc", -1, 101, None):
            with self.assertRaises(ValueError):
                validate_score(bad)


if __name__ == "__main__":
    unittest.main()
