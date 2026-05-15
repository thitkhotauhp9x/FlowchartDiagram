from contextvars import ContextVar

from flowchart_diagram.models.elements.flow import Flow
from flowchart_diagram.models.elements.process import Process
from flowchart_diagram.models.flow_chart import FlowChart
from flowchart_diagram.models.elements.base_element import BaseElement
from flowchart_diagram.models.elements.terminator import Terminator
from flowchart_diagram.models.elements.decision import Decision


FLOWCHART = ContextVar[FlowChart]("FlowChart", default=FlowChart())


def append_element(element: BaseElement) -> None:
    flowchart = FLOWCHART.get()
    if isinstance(element, Terminator):
        flowchart.terminators.append(element)
    elif isinstance(element, Process):
        flowchart.processes.append(element)
    elif isinstance(element, Flow):
        flowchart.flows.append(element)
    elif isinstance(element, Decision):
        flowchart.decisions.append(element)
    else:
        raise TypeError(f"Don't know how to append element: {type(element)}")
    FLOWCHART.set(flowchart)


def get_flowchart() -> FlowChart:
    return FLOWCHART.get()
