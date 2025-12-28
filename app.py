from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl
import random
import string

from store import UrlStore

app = FastAPI()
store = UrlStore()

BASE_URL = "http://localhost:8000"


class ShortenRequest(BaseModel):
    long_url: HttpUrl


def _create_code(length=6):
    chars = string.ascii_letters + string.digits
    return "".join(random.choice(chars) for _ in range(length))


@app.post("/shorten")
def shorten_url(req: ShortenRequest):
    code = _create_code()

    # handle rare collision
    while store.exists(code):
        code = _create_code()

    store.save(code, str(req.long_url))
    return {"short_url": f"{BASE_URL}/{code}"}


@app.get("/{code}")
def redirect(code: str):
    url = store.get(code)
    if not url:
        raise HTTPException(status_code=404, detail="Invalid short URL")

    store.increment(code)
    return RedirectResponse(url)


@app.get("/stats/{code}")
def stats(code: str):
    if not store.exists(code):
        raise HTTPException(status_code=404, detail="Not found")

    return {"clicks": store.clicks(code)}
