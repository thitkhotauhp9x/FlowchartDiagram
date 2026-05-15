from langchain_core.tools import tool
from hat.cat.diagrams.flowchart.models.elements.element_type import ElementType
from hat.cat.diagrams.flowchart.databases.flowchart import append_element
# from hat.cat.diagrams.flowchart.main import flowchart
from hat.cat.diagrams.flowchart.models.elements.terminator import Terminator
from hat.cat.diagrams.flowchart.models.ids.terminator_id import TerminatorId


@tool
def create_terminator(name: str, element_id: TerminatorId) -> str:
    """
    Create a terminator in a flowchart.
    :param name: Name of the terminator.
    :param element_id: Identifier for the terminator element.
    :return: a status
    """
    terminator = Terminator(name=name, element_id=element_id, element_type=ElementType.TERMINATOR)
    append_element(terminator)
    return "Done"
