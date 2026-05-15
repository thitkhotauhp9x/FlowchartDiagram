from contextvars import ContextVar

from hat.cat.diagrams.flowchart.models.elements.flow import Flow
from hat.cat.diagrams.flowchart.models.elements.process import Process
from hat.cat.diagrams.flowchart.models.flow_chart import FlowChart
from hat.cat.diagrams.flowchart.models.elements.base_element import BaseElement
from hat.cat.diagrams.flowchart.models.elements.terminator import Terminator
from hat.cat.diagrams.flowchart.models.elements.decision import Decision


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
