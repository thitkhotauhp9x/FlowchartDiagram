from langchain_core.tools import tool

from hat.cat.diagrams.flowchart.databases.flowchart import append_element
from hat.cat.diagrams.flowchart.models.elements.decision import Decision
from hat.cat.diagrams.flowchart.models.elements.element_type import ElementType
# from hat.cat.diagrams.flowchart.main import flowchart
from hat.cat.diagrams.flowchart.models.ids.decision_id import DecisionId


@tool
def create_decision(name: str, element_id: DecisionId) -> str:
    """
    Create a decision in a flowchart.
    :param name: Name of the decision.
    :param element_id: Identifier for the decision element.
    :return: a status
    """
    decision = Decision(name=name, element_id=element_id, element_type=ElementType.DECISION)
    append_element(decision)

    return "Done"
