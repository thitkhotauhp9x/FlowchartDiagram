from flowchart_diagram.models.elements.base_element import BaseElement
from flowchart_diagram.models.ids.decision_id import DecisionId
from flowchart_diagram.models.ids.flow_id import FlowId
from flowchart_diagram.models.ids.process_id import ProcessId
from flowchart_diagram.models.ids.terminator_id import TerminatorId


class Flow(BaseElement):
    element_id: FlowId
    source: ProcessId | TerminatorId | DecisionId
    target: ProcessId | TerminatorId | DecisionId