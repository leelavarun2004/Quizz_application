QUIZ APPLICATION

Requirements:
- Python 3.x
- No external packages or framework required

Run:
1. Open a terminal in the quiz_application folder.
2. Run: python src/main.py
3. Register a user, then log in.
4. Use the menu to create, take, view, and search quizzes.

Run tests:
python -m unittest discover -s tests -v

Data is stored locally in:
- data/quizzes.json
- data/users.json

Note: This is a learning project. SHA-256 password hashing is included for
basic demonstration, but production applications should use a password-hashing
algorithm designed for passwords, such as Argon2 or bcrypt.
