from pydantic import BaseModel
from hat.cat.diagrams.flowchart.models.elements.decision import Decision
from hat.cat.diagrams.flowchart.models.elements.flow import Flow
from hat.cat.diagrams.flowchart.models.elements.process import Process
from hat.cat.diagrams.flowchart.models.elements.terminator import Terminator



class FlowChart(BaseModel):
    flows: list[Flow] = []
    processes: list[Process] = []
    terminators: list[Terminator] = []
    decisions: list[Decision] = []
