import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from user import User, save_users, load_users


class UserTests(unittest.TestCase):
    def test_password_check(self):
        user = User("Ravi", "pass123")
        self.assertTrue(user.check_password("pass123"))
        self.assertFalse(user.check_password("wrong"))

    def test_add_score(self):
        user = User("Ravi", "pass123")
        user.add_score("Python Basics", 4, 5)
        self.assertEqual(user.scores[0]["score"], 4)

    def test_save_and_load_users(self):
        user = User("Ravi", "pass123")
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "users.json"
            save_users({"ravi": user}, file_path)
            loaded = load_users(file_path)
            self.assertTrue(loaded["ravi"].check_password("pass123"))


if __name__ == "__main__":
    unittest.main()
