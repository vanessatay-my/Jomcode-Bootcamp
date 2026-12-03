# # WORKED EXAMPLE 1: Import a standard module
from pathlib import Path
path = Path("posts") / "draft.json"
print(path.name)
print(path.suffix)

# # WORKED EXAMPLE 2: A class and an instance
class Post:
    def __init__(self, title: str):
        self.title = title.strip()

    def preview(self) -> str:
        return self.title[:5]

post = Post(" Hello world ")
print(post.preview())

# # WORKED EXAMPLE 3: Annotations and optional values
def image_label(path: str | None) -> str:
    return "No image" if path is None else path

print(image_label(None))
print(image_label("a/photo.png"))

# # WORKED EXAMPLE 4: Qualified names and entry points
import json

def main():
    print(json.dumps({"ok": True}))

if __name__ == "__main__":
    main()