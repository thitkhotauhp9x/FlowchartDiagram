from pydantic import BaseModel
from flowchart_diagram.models.elements.decision import Decision
from flowchart_diagram.models.elements.flow import Flow
from flowchart_diagram.models.elements.process import Process
from flowchart_diagram.models.elements.terminator import Terminator



class FlowChart(BaseModel):
    flows: list[Flow] = []
    processes: list[Process] = []
    terminators: list[Terminator] = []
    decisions: list[Decision] = []
