from fastapi import FastAPI, HTTPException, status
from schemas import BookmarkCreate, BookmarkRead, BookmarkUpdate
from datetime import datetime
app = FastAPI()


bookmark : dict[int, dict] = {}
_next_id = 1


@app.get("/health")
def healthCheck():
    return {"status" : "ok"}


@app.get("/bookmark", response_model=list[BookmarkRead])
def read_bookmarks() -> list[dict]:
    return list(bookmark.values())

@app.get("/bookmark/{id}", response_model=BookmarkRead)
def read_bookmark(id: int) -> dict:
    if id not in bookmark:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= f"Bookmark id {id} NOT FOUND" 
        )
    return bookmark[id]

@app.post("/bookmark", response_model=BookmarkRead, status_code=status.HTTP_201_CREATED)
def create_bookmark(data: BookmarkCreate) -> dict:
    global _next_id
    mark = {
        "id" : _next_id,
        "title" : data.title,
        "content" : data.content,
        "created_at" : datetime.now()
    }
    bookmark[_next_id] = mark
    _next_id += 1
    return mark


@app.patch("/bookmark/{id}", response_model=BookmarkRead)
def update_bookmark(id : int , data:BookmarkUpdate) -> dict:
    book = bookmark.get(id)
    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Bookmark Id {id} NOT FOUND"
        )
    updates = data.model_dump(exclude_unset=True)
    book.update(updates)
    return book

@app.delete("/bookmark/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_bookmark(id : int) -> None:
    if id not in bookmark:
        raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Bookmark Id {id} NOT FOUND"
            )
    del bookmark[id]