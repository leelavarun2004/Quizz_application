import json
from pathlib import Path
import hashlib


class User:
    """Stores basic user information and quiz scores."""

    def __init__(self, username, password, scores=None):
        self.username = username
        self.password_hash = self.hash_password(password)
        self.scores = scores if scores is not None else []

    @staticmethod
    def hash_password(password):
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    def check_password(self, password):
        return self.password_hash == self.hash_password(password)

    def add_score(self, quiz_title, score, total):
        self.scores.append({
            "quiz_title": quiz_title,
            "score": score,
            "total": total
        })

    def to_dict(self):
        return {
            "username": self.username,
            "password_hash": self.password_hash,
            "scores": self.scores
        }

    @classmethod
    def from_dict(cls, data):
        user = cls.__new__(cls)
        user.username = data["username"]
        user.password_hash = data["password_hash"]
        user.scores = data.get("scores", [])
        return user


def load_users(file_path):
    path = Path(file_path)
    if not path.exists():
        return {}

    try:
        with path.open("r", encoding="utf-8") as file:
            saved = json.load(file)
        return {item["username"].lower(): User.from_dict(item) for item in saved}
    except (json.JSONDecodeError, KeyError, TypeError):
        raise ValueError("User data file is invalid or damaged.")


def save_users(users, file_path):
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump([user.to_dict() for user in users.values()],
                  file, indent=4)
