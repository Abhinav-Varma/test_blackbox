from typing import List
from pydantic import BaseModel


class OutputField(BaseModel):
    target: str
    expression: str


class OutputSpec(BaseModel):
    fields: List[OutputField]
