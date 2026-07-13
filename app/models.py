from pydantic import BaseModel


class Analytics(BaseModel):
    id: int
    name: str
    done: bool = False
    owner: str | None = None
