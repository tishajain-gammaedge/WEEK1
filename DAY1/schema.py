from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class RFPCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=10)
    budget: float = Field(gt=0)


class RFPUpdate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=10)
    budget: float = Field(gt=0)
    status: str = Field(pattern="^(open|closed)$")


class RFPResponse(BaseModel):
    id: int
    title: str
    description: str
    budget: float
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)