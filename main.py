from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

posts: list[dict] = [
    {
        "id": 1,
        "author": "Random Person",
        "title": "Fast API python",
        "content": "This framework is easy to use.",
        "date_posted": "April 20, 2025.",
    },
    {
        "id": 2,
        "author": "Random Person 2",
        "title": "Fast API python framework",
        "content": "This framework is easy and reliable to use.",
        "date_posted": "April 21, 2025.",
    },
]


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
@app.get("/posts", response_class=HTMLResponse, include_in_schema=False)
def home():
    return f"<h1>{posts[0]["title"]}</h1>"


@app.get("/api/posts")
def get_posts():
    return posts
