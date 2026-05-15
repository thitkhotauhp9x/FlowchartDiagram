from enum import StrEnum


class ElementType(StrEnum):
    DECISION = "DECISION"
    FLOW = "FLOW"
    PROCESS = "PROCESS"
    TERMINATOR = "TERMINATOR"
