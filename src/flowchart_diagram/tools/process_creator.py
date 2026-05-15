from langchain_core.tools import tool

from flowchart_diagram.databases.flowchart import append_element
from flowchart_diagram.models.elements.element_type import ElementType
from flowchart_diagram.models.elements.process import Process
from flowchart_diagram.models.ids.process_id import ProcessId


@tool
def create_process(name: str, process_id: ProcessId) -> str:
    """
    Create a process in a flowchart.
    :param name: Name of the process.
    :param process_id: Identifier for the process element.
    :return: a status
    """
    process = Process(name=name, element_id=process_id, element_type=ElementType.PROCESS)
    append_element(process)
    return "Done"
