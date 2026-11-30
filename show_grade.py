"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "0251f5fe439cb9d167a0592582c24ef7"
GRADE_HASH = "e43a5c0d5758f4e6964579427ed12b1d41a58b53ff6b4dbac677f89d8939eaea"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
