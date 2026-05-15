from langchain_core.tools import tool

from flowchart_diagram.databases.flowchart import FLOWCHART
from flowchart_diagram.models.flow_chart import FlowChart


@tool
def get_flowchart() -> FlowChart:
    """
    :return: the current flowchart object
    """
    return FLOWCHART.get()
