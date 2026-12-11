from typing import Annotated

from pydantic import BaseModel, Field, StringConstraints


class CreateConductoresSchema(BaseModel):
    nombre: Annotated[str, StringConstraints(strip_whitespace=True, min_length=2)]
    licencia: str = Field(min_length=6, max_length=20)
