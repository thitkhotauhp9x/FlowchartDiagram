from abc import ABC, abstractmethod


class BaseFlowchartTable(ABC):
    @abstractmethod
    def insert_row(self, session_id: str, flowchart: str) -> None:
        pass

    @abstractmethod
    def update_flowchart(self, session_id: str, flowchart: str) -> None:
        pass

    @abstractmethod
    def select_flowchart(self, session_id: str) -> str:
        pass
