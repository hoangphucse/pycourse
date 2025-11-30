from pydantic import BaseModel, EmailStr


# Shared field
class UserBase(BaseModel):
    name: str
    email: EmailStr


# Input for sign-up
class UserCreate(UserBase):
    password: str


# Output when returning user
class UserRead(UserBase):
    id: int
    role: str

    class Config:
        orm_mode = True  # tells Pydantic to read SQLAlchemy models
