# shared setup
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app = FastAPI(title="JomCode Chapter 14")

# Worked example 1: Health endpoint
@app.get("/health")
def health():
    return {"ok": True}

# WORKED EXAMPLE 2: Path and query parameters
@app.get("/posts/{post_id}")
def read_post(post_id: int, preview: bool = False):
    return {"id": post_id, "preview": preview}

# Worked example 3: Validated request body
class PostCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=160)
    content: str

@app.post("/posts")
def create_post(post: PostCreate):
    return {"message": "Post created successfully"}

# Worked example 4: Explicit HTTP error
@app.get("/missing")
def missing():
    raise HTTPException(404, "Post not found")

# EXERCISE 1
@app.get("/greeting")
def greeting(name: str = "Reader"):
    return {"message": f"Hello, {name}."}

# EXERCISE 2
@app.post("/checked-posts")
def create_post(post: PostCreate):
    title = post.title.strip()
    if title == "":
        raise HTTPException(422, "Title cannot be empty")
    return {"title": title}