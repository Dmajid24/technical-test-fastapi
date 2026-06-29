from pydantic import BaseModel
class TaskCreate(BaseModel):
    title: str
    status: str

class TaskUpdate(BaseModel):
    title: str
    status: str