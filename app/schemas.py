from pydantic import BaseModel
from typing import Optional

# -------------------------------
# Tickets
# -------------------------------
class TicketCreate(BaseModel):
    title: str
    description: str
    status: Optional[str] = "open"

class Ticket(BaseModel):
    id: int
    title: str
    description: str
    status: str

    class Config:
        orm_mode = True

# -------------------------------
# Users
# -------------------------------
class UserCreate(BaseModel):
    username: str
    email: str
    password: str  # plaintext password for signup

class UserOut(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        orm_mode = True

class UserLogin(BaseModel):
    username: str
    password: str

    class Config:
        orm_mode = True

# -------------------------------
# Token
# -------------------------------
class Token(BaseModel):
    access_token: str
    token_type: str
