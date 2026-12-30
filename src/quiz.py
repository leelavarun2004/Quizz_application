import json
from pathlib import Path


class Quiz:
    """Stores quiz details and provides quiz-related operations."""

    def __init__(self, title, questions=None):
        self.title = title
        self.questions = questions if questions is not None else []

    def add_question(self, question, options, answer):
        if not question.strip():
            raise ValueError("Question cannot be empty.")
        if len(options) < 2:
            raise ValueError("A question must have at least two options.")
        if not 1 <= answer <= len(options):
            raise ValueError("Correct answer must match an option number.")

        self.questions.append({
            "question": question,
            "options": options,
            "answer": answer
        })

    def to_dict(self):
        return {"title": self.title, "questions": self.questions}

    @classmethod
    def from_dict(cls, data):
        return cls(data["title"], data.get("questions", []))


def load_quizzes(file_path):
    path = Path(file_path)
    if not path.exists():
        return {}

    try:
        with path.open("r", encoding="utf-8") as file:
            saved = json.load(file)
        return {item["title"].lower(): Quiz.from_dict(item) for item in saved}
    except (json.JSONDecodeError, KeyError, TypeError):
        raise ValueError("Quiz data file is invalid or damaged.")


def save_quizzes(quizzes, file_path):
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump([quiz.to_dict() for quiz in quizzes.values()],
                  file, indent=4)
