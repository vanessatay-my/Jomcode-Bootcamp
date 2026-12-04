# # WORKED EXAMPLE 1: Handle a known conversion error
from dbm import error
from email.mime import text


def parse_count(text):
    try:
        return int(text)
    except ValueError:
        return None

print(parse_count("12"))
print(parse_count("twelve"))

def check_number(text):
    try:
        return int(text)
    except ValueError:
        return "Not a number"

print(check_number("twelve"))

# # WORKED EXAMPLE 2: Raise a useful error
def clean_title(text):
    title = text.strip()
    if not title:
        raise ValueError("Title is required")
    return title

try:
    clean_title(" ")
except ValueError as error:
    print(error)

# WORKED EXAMPLE 3: Boundary Assertions
def allowed_size(size):
    return 0 < size <= 5 * 1024 * 1024

assert not allowed_size(0)
assert allowed_size(5 * 1024 * 1024)
assert not allowed_size(5 * 1024 * 1024 + 1)
print("3 checks passed")

# # WORKED EXAMPLE 4: Inspect Intermediate Values
raw = " Hello "
cleaned = raw.strip()
print(repr(raw), len(raw))
print(repr(cleaned), len(cleaned))
assert len(cleaned) == 5

# EXERCISE 1: Nonnegative Counts
def nonnegative_count(text):
    try:
        number = int(text)
        if number < 0:
            return None
        else:
            return number
        except ValueError:
            return None

print(nonnegative_count("0"))
print(nonnegative_count("-1"))
print(nonnegative_count("abc"))
