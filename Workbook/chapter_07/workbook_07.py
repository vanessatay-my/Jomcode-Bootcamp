# # WORKED EXAMPLE 1: A reusable preview
from turtle import title


def preview(text, limit=5):
    return text.strip()[:limit]

print(preview(" Hello world "))
print(preview(" Hello world ", limit=8))

# # WORKED EXAMPLE 2: Return several results
def clean_fields(title, body):
    return title.strip(), body.strip()

title, body = clean_fields(" Hi ", " Welcome ")
print(title)
print(body)

def clean_fields(title, body):
    return title.strip(), body.strip()

# # WORKED EXAMPLE 3: Local scope
title = "Outside"
def label():
    title = "Inside"
    return title
print(label())
print(title)

# # WORKED EXAMPLE 4: Guard clauses
def can_edit(user_id, author_id):
    if user_id is None:
        return False
    return user_id == author_id

print(can_edit(None, "a"))
print(can_edit("a", "a"))

def can_edit(user_id, author_id):
    if user_id is None:
        return False
    return user_id == author_id

print(can_edit(None, "a"))
print(can_edit("b", "b"))