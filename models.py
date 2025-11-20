from pydantic import BaseModel

class CreateMovie(BaseModel):
    title: str
    director: str

class Movie(CreateMovie):
    id:int