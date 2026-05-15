from langchain_core.tools import tool

from hat.cat.diagrams.flowchart.databases.flowchart import FLOWCHART
from hat.cat.diagrams.flowchart.models.flow_chart import FlowChart


@tool
def get_flowchart() -> FlowChart:
    """
    :return: the current flowchart object
    """
    return FLOWCHART.get()
