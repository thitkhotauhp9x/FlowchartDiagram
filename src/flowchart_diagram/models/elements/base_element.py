from pydantic import BaseModel

from flowchart_diagram.models.elements.element_type import ElementType
from flowchart_diagram.models.ids.element_id import ElementId


class BaseElement(BaseModel):
    element_id: ElementId
    element_type: ElementType
    name: str
