from pydantic import BaseModel

from hat.cat.diagrams.flowchart.models.elements.element_type import ElementType
from hat.cat.diagrams.flowchart.models.ids.element_id import ElementId


class BaseElement(BaseModel):
    element_id: ElementId
    element_type: ElementType
    name: str
