from hat.cat.diagrams.flowchart.models.elements.base_element import BaseElement
from hat.cat.diagrams.flowchart.models.ids.decision_id import DecisionId
from hat.cat.diagrams.flowchart.models.ids.flow_id import FlowId
from hat.cat.diagrams.flowchart.models.ids.process_id import ProcessId
from hat.cat.diagrams.flowchart.models.ids.terminator_id import TerminatorId


class Flow(BaseElement):
    element_id: FlowId
    source: ProcessId | TerminatorId | DecisionId
    target: ProcessId | TerminatorId | DecisionId