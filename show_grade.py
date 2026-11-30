"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "43f45d5b6efd7c39aac32844c48b1c48"
GRADE_HASH = "92632abea26eb983adf2eff4521c640054b55a99d71cd5e8ef9ff4bc7eb72d6d"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
