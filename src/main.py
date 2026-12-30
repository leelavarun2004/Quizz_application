from pathlib import Path
try:
    from .quiz import Quiz, load_quizzes, save_quizzes
    from .user import User, load_users, save_users
    from .utils import get_non_empty_input, get_integer, pause
except ImportError:
    from quiz import Quiz, load_quizzes, save_quizzes
    from user import User, load_users, save_users
    from utils import get_non_empty_input, get_integer, pause


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
QUIZ_FILE = DATA_DIR / "quizzes.json"
USER_FILE = DATA_DIR / "users.json"


def create_quiz(quizzes):
    print("\\n--- Create Quiz ---")
    title = get_non_empty_input("Enter quiz title: ")
    if title.lower() in quizzes:
        print("A quiz with this title already exists.")
        return

    quiz = Quiz(title)
    count = get_integer("How many questions? ", 1)

    for number in range(1, count + 1):
        print(f"\\nQuestion {number}")
        question = get_non_empty_input("Enter question: ")
        options = []
        option_count = get_integer("How many options? (minimum 2): ", 2)

        for index in range(option_count):
            options.append(get_non_empty_input(f"Option {index + 1}: "))

        answer = get_integer(
            f"Enter correct option number (1-{option_count}): ",
            1, option_count
        )
        quiz.add_question(question, options, answer)

    quizzes[title.lower()] = quiz
    save_quizzes(quizzes, QUIZ_FILE)
    print("\\nQuiz created successfully!")


def take_quiz(quizzes, users, current_user):
    print("\\n--- Take Quiz ---")
    if not quizzes:
        print("No quizzes are available.")
        return

    view_all_quizzes(quizzes)
    title = get_non_empty_input("Enter the quiz title: ").lower()
    quiz = quizzes.get(title)

    if quiz is None:
        print("Quiz not found.")
        return

    score = 0
    for number, item in enumerate(quiz.questions, start=1):
        print(f"\\n{number}. {item['question']}")
        for index, option in enumerate(item["options"], start=1):
            print(f"  {index}. {option}")

        answer = get_integer("Your answer: ", 1, len(item["options"]))
        if answer == item["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect. Correct answer: {item['answer']}")

    total = len(quiz.questions)
    current_user.add_score(quiz.title, score, total)
    save_users(users, USER_FILE)
    print(f"\\nQuiz completed! Your score: {score}/{total}")


def view_all_quizzes(quizzes):
    print("\\n--- All Quizzes ---")
    if not quizzes:
        print("No quizzes found.")
        return

    for number, quiz in enumerate(quizzes.values(), start=1):
        print(f"{number}. {quiz.title} ({len(quiz.questions)} questions)")


def search_quizzes(quizzes):
    print("\\n--- Search Quizzes ---")
    term = get_non_empty_input("Enter title or keyword: ").lower()
    matches = [
        quiz for quiz in quizzes.values()
        if term in quiz.title.lower()
        or any(term in q["question"].lower() for q in quiz.questions)
    ]

    if not matches:
        print("No matching quizzes found.")
        return

    print("Matching quizzes:")
    for quiz in matches:
        print(f"- {quiz.title} ({len(quiz.questions)} questions)")


def register_user(users):
    print("\\n--- Register ---")
    username = get_non_empty_input("Choose a username: ")
    if username.lower() in users:
        print("Username already exists.")
        return

    password = get_non_empty_input("Choose a password: ")
    users[username.lower()] = User(username, password)
    save_users(users, USER_FILE)
    print("Registration successful. You can now log in.")


def login_user(users):
    print("\\n--- Login ---")
    username = get_non_empty_input("Username: ").lower()
    password = get_non_empty_input("Password: ")
    user = users.get(username)

    if user and user.check_password(password):
        print(f"Welcome, {user.username}!")
        return user

    print("Invalid username or password.")
    return None


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    try:
        quizzes = load_quizzes(QUIZ_FILE)
        users = load_users(USER_FILE)
    except ValueError as error:
        print(f"Data error: {error}")
        return

    print("===== QUIZ APPLICATION =====")
    current_user = None

    while current_user is None:
        print("\\n1. Register")
        print("2. Login")
        print("3. Exit")
        choice = get_integer("Choose an option: ", 1, 3)

        if choice == 1:
            register_user(users)
        elif choice == 2:
            current_user = login_user(users)
        else:
            print("Goodbye!")
            return

    while True:
        print("\\n===== MAIN MENU =====")
        print("1. Create a quiz")
        print("2. Take a quiz")
        print("3. View all quizzes")
        print("4. Search for quizzes")
        print("5. Exit")

        choice = get_integer("Choose an option: ", 1, 5)

        try:
            if choice == 1:
                create_quiz(quizzes)
            elif choice == 2:
                take_quiz(quizzes, users, current_user)
            elif choice == 3:
                view_all_quizzes(quizzes)
            elif choice == 4:
                search_quizzes(quizzes)
            else:
                print("Goodbye!")
                break
        except (OSError, ValueError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
