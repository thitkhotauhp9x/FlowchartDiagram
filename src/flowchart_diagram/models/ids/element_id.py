from typing import Annotated

from pydantic import BaseModel, Field


class ElementId(BaseModel):
    data: Annotated[str, Field(description="Unique ID value for the process.")]
