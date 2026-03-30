from pydantic import BaseModel, Field, StrictInt
from typing import Optional

class Student(BaseModel):  
    name: str = Field(..., min_length=3, max_length=30)
    id: int = Field(..., gt=0, title='Employee ID')
    phone: str = Field(..., pattern=r"^01[3-9]\d{8}$",example="01712345678")
    age: Optional[StrictInt] = Field(default=None, ge=21)
    faculty: Optional[str] = Field(None,example="rahim@gmail.com")