import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from quiz import Quiz, save_quizzes, load_quizzes


class QuizTests(unittest.TestCase):
    def test_add_question(self):
        quiz = Quiz("Python Basics")
        quiz.add_question("2 + 2?", ["3", "4"], 2)
        self.assertEqual(len(quiz.questions), 1)

    def test_empty_question_is_rejected(self):
        quiz = Quiz("Python Basics")
        with self.assertRaises(ValueError):
            quiz.add_question("", ["A", "B"], 1)

    def test_save_and_load_quizzes(self):
        quiz = Quiz("Python Basics")
        quiz.add_question("Python is a language?", ["Yes", "No"], 1)
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "quizzes.json"
            save_quizzes({"python basics": quiz}, file_path)
            loaded = load_quizzes(file_path)
            self.assertIn("python basics", loaded)
            self.assertEqual(loaded["python basics"].title, "Python Basics")


if __name__ == "__main__":
    unittest.main()
