from langchain_core.tools import tool

from hat.cat.diagrams.flowchart.databases.flowchart import append_element
from hat.cat.diagrams.flowchart.models.elements.element_type import ElementType
from hat.cat.diagrams.flowchart.models.elements.process import Process
from hat.cat.diagrams.flowchart.models.ids.process_id import ProcessId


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
