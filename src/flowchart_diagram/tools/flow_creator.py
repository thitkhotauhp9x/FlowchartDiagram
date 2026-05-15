from langchain_core.tools import tool

from flowchart_diagram.databases.flowchart import append_element
from flowchart_diagram.models.elements.element_type import ElementType
# from flowchart_diagram.main import flowchart
from flowchart_diagram.models.elements.flow import Flow
from flowchart_diagram.models.ids.decision_id import DecisionId
from flowchart_diagram.models.ids.flow_id import FlowId
from flowchart_diagram.models.ids.process_id import ProcessId
from flowchart_diagram.models.ids.terminator_id import TerminatorId


@tool
def create_flow(
    name: str,
    element_id: FlowId,
    source: ProcessId | TerminatorId | DecisionId,
    target: ProcessId | TerminatorId | DecisionId,
) -> str:
    """
    Create a flow in a flowchart
    :param name: Name of the flow.
    :param element_id: Identifier for the flow element.
    :param source: ID of the source element (process, terminator, or decision)
    :param target: ID of the target element (process, terminator, or decision)
    :return:
    """
    flow = Flow(name=name, element_id=element_id, source=source, target=target, element_type=ElementType.FLOW)

    append_element(flow)
    return "Done"
