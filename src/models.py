from pydantic import BaseModel


class JobInput(BaseModel):
    title: str
    description: str
    budget: float
    deadline: str  # ISO format: "YYYY-MM-DD"